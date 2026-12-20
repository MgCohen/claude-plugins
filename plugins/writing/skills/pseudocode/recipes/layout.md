# Layout

Use a layout for the folders and the files of a concept, and the role of each one.

## Template

Replace each `<…>`. Delete the lines that the concept does not need.

```text
LAYOUT: <Name>
    <Folder>/                                    // <role>
        <File>                                   // <role>
        optional <Folder>/                       // <role>
        many <Kind>/                             // one folder for each <kind>
            <file of the kind>                   // <role>
```

## Keywords

| Keyword | Use |
|---|---|
| `LAYOUT:` | The name of the layout |
| `<Folder>/` | A folder, with a slash at the end |
| `optional` | A folder or a file that can be missing |
| `many <Kind>/` | One folder for each item of a kind |

## Guidance

- Use indentation for the folder tree. Do not use box characters.
- Write a role or a kind of file, not a real file name: `command`, `handler`, `module class`. Write a real name only if it is fixed.
- Put the rule of a folder in a comment: `// a slice uses only its own types`.
- To give a real sample, add a second layout with the sample names, under the general layout.
