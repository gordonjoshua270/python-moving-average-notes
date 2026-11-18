# Compute a complete-window moving average: implementation

## What the example does

Use a prefix sum to avoid summing every window from scratch. Only full windows are emitted; floating-point cancellation can affect long series.

The public function is `solve(value)`. The JSON input contract can be seen in this concrete example:

```json
{
  "items": [
    1,
    2,
    3,
    4
  ],
  "width": 2
}
```

Expected result:

```json
[
  1.5,
  2.5,
  3.5
]
```

Run `python3 example.py` for the Python representation of the result. `solution.py` contains the full implementation and can also be imported by another script.

## Scope

The function implements exactly the behavior described above. It does not perform network or filesystem access. Python exceptions indicate unsupported input; the next lesson turns them into a command-line error response. Review the limitations before reusing it in an application.
