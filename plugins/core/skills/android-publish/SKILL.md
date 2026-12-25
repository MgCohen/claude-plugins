---
name: android-publish
description: Send an Android APK from the PC of the user to their phone with Firebase App Distribution and the App Tester app. Use when the user asks to send, publish, upload or distribute an Android build or APK to their phone or to testers, to prepare a project (Unity, MAUI or native Android) for this, or when such an upload fails. It is not for Google Play.
---

# Send an Android build to the phone

```
build command of the project → APK → publish.sh (checks, upload) → App Tester → the user taps to update
```

Each project builds in its own way. This skill starts at the APK, and it is the same for each project.

## Rules

- Publish only if the user asked for it. An upload sends a notification to the phone.
- Run the steps on the PC of the user. The Firebase sign-in and the signing key are there. In a cloud session, connect to that PC first.
- Do not change the signing key of an app. The phone refuses the update, and the user must remove the app and its data.
- Do not write the email address of a tester in a repository.

## Publish

The project has an `android-publish.conf`. If it does not, prepare the project first.

1. If the user wants a new build, increase the version code. Then run the `BUILD` command from the folder of the file. Some build scripts increase the version code themselves.
2. Check the APK:

   ```bash
   bash "${CLAUDE_PLUGIN_ROOT}/skills/android-publish/scripts/publish.sh" check <path>/android-publish.conf
   ```

3. Publish it. Write in the release notes what changed for the user:

   ```bash
   bash "${CLAUDE_PLUGIN_ROOT}/skills/android-publish/scripts/publish.sh" publish <path>/android-publish.conf "<release notes>"
   ```

4. Give the user the version and the link for testers from the output.

To send a specific file, add its path as the last argument. A relative path starts at the folder of `android-publish.conf`.

## Prepare a project

All test apps are in one Firebase project, `mecha-town-7c41e`. Its group `testers` already has the user, so a new app needs no new tester.

1. Make sure that the PC is ready (see "Prepare a PC").
2. Read the package name from a real APK or from the project settings. Do not use a default name such as `com.DefaultCompany.*`. The package name of a registered app cannot change.
3. Look for the app: `firebase apps:list ANDROID --project mecha-town-7c41e`.
4. If it is not there, register it:

   ```bash
   firebase apps:create ANDROID "<App name>" --package-name <package> --project mecha-town-7c41e
   ```

5. Write `android-publish.conf` in the project:

   ```
   APP_ID=1:221622817119:android:<id>
   PACKAGE=com.example.app
   APK_DIR=build
   APK_NAME=MyApp-[0-9.]+\.apk
   BUILD=bash build.sh
   LOCK=
   ```

   | Key | Value |
   |---|---|
   | `APP_ID` | The App ID from step 3 or 4. It is not a secret |
   | `PACKAGE` | The package name |
   | `APK_DIR` | The folder of the APK, relative to this file. Empty = the same folder |
   | `APK_NAME` | A regular expression for the full file name. If more than one file matches, the script uses the highest version |
   | `BUILD` | The build command. The script does not run it |
   | `LOCK` | Optional. A file that exists while a build is in progress |

6. If the project is a git repository, add `android-publish.last` to `.gitignore`. The script writes the last version code and signing certificate there.
7. Publish the first build.

## Prepare a PC

1. Install the CLI: `npm install -g firebase-tools`.
2. Check the sign-in: `firebase login:list`.
3. If there is no account, open the sign-in in a window. The user only clicks in the browser:

   ```powershell
   Start-Process cmd.exe -ArgumentList '/k', 'firebase login --reauth --interactive'
   ```

   Without `--interactive`, the CLI detects an AI agent and does not open the browser. Without `--reauth`, it asks questions that the user must answer with the keyboard.

The PC also needs `java` and the Android SDK build-tools.

## Prepare a phone

The user does this one time:

1. Open the invitation email from Firebase and accept it with the Google account of the tester.
2. Install App Tester, and permit it to install apps.

To add a person, run `firebase appdistribution:testers:add <email> --group-alias testers --project mecha-town-7c41e`. That person can then get all the test apps, so ask the user first.

## Failures

| Message | Cause | Action |
|---|---|---|
| `a build is in progress` | The `LOCK` file exists | Wait for the build. Do not delete the file of another session |
| `versionCode ... is not higher` | The version did not increase, or this build is already published | Increase the version code and build again |
| `the signing key is different` | The APK comes from another PC or another keystore | Build with the usual key. A debug key is different on each PC |
| `the package is ...` | The file is a different app | Correct `APK_NAME`, or register the other app |
| Firebase shows an authentication error | The sign-in is missing or expired | Do "Prepare a PC", step 3 |
| The phone shows a package conflict | The installed app has a different key | The user removes the app from the phone, then installs again. This deletes its data |
