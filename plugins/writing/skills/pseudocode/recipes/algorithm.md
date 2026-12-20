# Algorithm

Use an algorithm for the steps and the decisions of a concept: a rule, a check or a handler.

## Template

Replace each `<…>`. Delete the parts that the concept does not need.

```text
ALGORITHM: <Name>
INPUT: <values>
OUTPUT: <result>

    IF <error condition>
        FAIL "<reason>"                          // TEST: <behavior>
    END IF
    <value> ← <start value>
    FOR EACH <item> IN <collection>
        ADD <Subroutine>(<item>) TO <value>
    END FOR
    RETURN <value>

SUBROUTINE: <Subroutine>
INPUT: <item>
OUTPUT: <result>

    <step>
    RETURN <result>
```

## Keywords

| Keyword | Use |
|---|---|
| `ALGORITHM:`, `SUBROUTINE:` | The name of the model, or of a part of it |
| `INPUT:`, `OUTPUT:` | The values in and out, in words |
| `IF`, `ELSE IF`, `ELSE`, `END IF` | A decision |
| `AND`, `OR`, `NOT` | Parts of a condition |
| `FOR EACH … IN`, `END FOR` | Each item of a collection |
| `WHILE`, `END WHILE` | Repeat while a condition is true |
| `ADD … TO` | Put an item in a collection |
| `RETURN` | Give the result and stop |
| `FAIL` | Stop with an error and its reason |

## Guidance

- Make each step one action or one decision that a reader can name. A step in words is correct: `run each after hook`.
- If a block has more than seven lines, move it to a `SUBROUTINE`. To call it, write its name with its input: `CheckSlice(slice)`.
- Show each error path with `FAIL`, or with a `RETURN` of an error. Do not put an error path only in a comment.
- Show the edge cases: an empty input, a missing value, a duplicate value.
- Put a `// TEST:` comment on each behavior that a test must prove. If the cost matters, put a `// COST:` comment on the line, for example `// COST: O(n)`.
