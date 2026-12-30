# MFA Coverage Map

Measure multi-factor enrollment for each team. Rows contain team, member ID and enrollment status. The latest row for a member within a team wins.

Use synthetic or approved local data. Keep real logs, identifiers and credentials out of version control. This is a focused review aid, and its results require human verification.

## Run locally

Use Python 3.11 or newer. All dependencies are in the standard library.

~~~sh
python main.py
python main.py example.json
python test_main.py
~~~

Copy the sample to a file outside this repository to try your own values. Pass its path to the program or use `python main.py -` to read JSON from standard input. The program writes its result to standard output. It makes no network calls.

## Example input

~~~json
[
  [
    "IT",
    "u1",
    true
  ],
  [
    "IT",
    "u2",
    false
  ],
  [
    "HR",
    "u3",
    true
  ]
]
~~~

## Expected output

~~~json
{
  "IT": {
    "percent": 50,
    "pending": [
      "u2"
    ]
  },
  "HR": {
    "percent": 100,
    "pending": []
  }
}
~~~

## Second case

For this input

~~~json
[
  [
    "A",
    "b",
    false
  ],
  [
    "A",
    "b",
    true
  ]
]
~~~

the result is

~~~json
{
  "A": {
    "percent": 100,
    "pending": []
  }
}
~~~

## Reuse

Import `analyze` from `main.py` to call the same logic on a decoded JSON value. Match the field names, types and units in the examples. The tests check both cases above. The examples use illustrative data.
