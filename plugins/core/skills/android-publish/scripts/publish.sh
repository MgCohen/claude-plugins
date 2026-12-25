#!/usr/bin/env bash
# Checks an APK, then sends it to Firebase App Distribution.
# Usage: publish.sh check   <android-publish.conf> [apk]
#        publish.sh publish <android-publish.conf> "<release notes>" [apk]
# Exit codes: 1 = failure, 2 = wrong usage or setup, 3 = a build is in progress, 4 = the phone would refuse the APK.
set -euo pipefail

stop() { echo "STOP: $2" >&2; exit "$1"; }
usage='usage: publish.sh check <conf> [apk] | publish.sh publish <conf> "<release notes>" [apk]'

mode="${1:-}"; conf="${2:-}"
case "$mode" in
  check) notes=""; apk="${3:-}" ;;
  publish) notes="${3:-}"; apk="${4:-}"; [ -n "$notes" ] || stop 2 "$usage" ;;
  *) stop 2 "$usage" ;;
esac
[ -f "$conf" ] || stop 2 "configuration file not found: $conf"

cd "$(dirname "$conf")"
conf=$(basename "$conf")
# The file is read as text. It does not run as a script.
value() { sed -n "s/^$1=//p" "$conf" | head -n 1 | tr -d '\r'; }
app_id=$(value APP_ID); package=$(value PACKAGE); apk_dir=$(value APK_DIR); apk_name=$(value APK_NAME); lock=$(value LOCK)
for key in APP_ID PACKAGE APK_NAME; do [ -n "$(value "$key")" ] || stop 2 "$key is missing in $conf"; done
state="$PWD/android-publish.last"

# A build that is in progress can leave an incomplete APK.
if [ -n "$lock" ] && [ -e "$lock" ]; then stop 3 "a build is in progress: $(cat "$lock")"; fi

if [ -z "$apk" ]; then
  name=$(ls "${apk_dir:-.}" | grep -E "^($apk_name)\$" | sort -V | tail -n 1 || true)
  [ -n "$name" ] || stop 2 "no APK matches $apk_name in ${apk_dir:-.}"
  apk="${apk_dir:-.}/$name"
fi
[ -f "$apk" ] || stop 2 "APK not found: $apk"

tools=""
for sdk in "${ANDROID_HOME:-}" "${ANDROID_SDK_ROOT:-}" "${LOCALAPPDATA:-}/Android/Sdk" "$HOME/Android/Sdk" "$HOME/Library/Android/sdk"; do
  sdk="${sdk//\\//}"
  if [ -d "$sdk/build-tools" ]; then
    # Preview versions such as 37.0.0-rc1 do not match.
    version=$(ls "$sdk/build-tools" | grep -E '^[0-9.]+$' | sort -V | tail -n 1 || true)
    if [ -n "$version" ]; then tools="$sdk/build-tools/$version"; break; fi
  fi
done
[ -n "$tools" ] || stop 2 "Android build-tools not found. Set ANDROID_HOME"
command -v java >/dev/null 2>&1 || stop 2 "java not found"

badging=$("$tools/aapt2" dump badging "$apk" | tr -d '\r' | grep '^package:') || stop 1 "aapt2 cannot read $apk"
apk_package=$(sed -E "s/^package: name='([^']*)'.*/\1/" <<<"$badging")
code=$(sed -E "s/.* versionCode='([^']*)'.*/\1/" <<<"$badging")
version_name=$(sed -E "s/.* versionName='([^']*)'.*/\1/" <<<"$badging")
certs=$(java -jar "$tools/lib/apksigner.jar" verify --print-certs "$apk" | tr -d '\r') || stop 4 "$apk has no valid signature"
cert=$(sed -n 's/.*certificate SHA-256 digest: //p' <<<"$certs" | head -n 1)
[ -n "$cert" ] || stop 1 "cannot read the certificate of $apk"
echo "APK $apk: $apk_package $version_name ($code)"

[ "$apk_package" = "$package" ] || stop 4 "the package is $apk_package, but $conf has $package"
if [ -f "$state" ]; then
  read -r last_code last_cert < <(tr -d '\r' < "$state") || true
  [ "$code" -gt "$last_code" ] || stop 4 "versionCode $code is not higher than the last upload ($last_code). Increase it and build again"
  [ "$cert" = "$last_cert" ] || stop 4 "the signing key is different from the last upload. The phone refuses this update"
fi
if [ "$mode" = check ]; then echo "CHECK OK"; exit 0; fi

command -v firebase >/dev/null 2>&1 || stop 2 "the Firebase CLI is not installed"
# The download link in the output contains an access token, so it is not printed.
firebase appdistribution:distribute "$apk" --app "$app_id" --groups testers --release-notes "$notes" | grep -v 'Download the release binary'
echo "$code $cert" > "$state"
echo "PUBLISHED $apk_package $version_name ($code)"
