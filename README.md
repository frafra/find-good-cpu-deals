This project is an example on how to use [browser-use](https://github.com/browser-use/browser-use) to automate tasks using LLMs.

Find good value Ryzen CPUs in on a Norwegian web shop. You can change the task by changing the prompt in `main.py`.

# Setup

## AI model

This example uses [OpenRouter](https://openrouter.ai/), but it is possible to choose different services by changing `main.py`.

```bash
cp env.example .env
```

Create an account on OpenRouter and set `OPENROUTER_API_KEY` in `.env`.

## Browser

Install Chromium and start it with remote debugging activated.

```bash
chromium-browser --remote-debugging-port=9222 &
disown
```

It is recommended to install uBlock Origin Lite and to enable the filtering of Cookie noticies in the Filters list.


# Run

Run:

```bash
uv run ./main.py
```

# Results

The JSON output that is generated can be easily processed with DuckDB:

```bash
duckdb -markdown < analysis.sql
```

## Example output

|        model        | price_nok | performance_cpubenchmark | value |
|---------------------|----------:|-------------------------:|------:|
| AMD Ryzen 7 5700X   | 1889      | 26608                    | 14.09 |
| AMD Ryzen 9 7900X   | 3989      | 51324                    | 12.87 |
| AMD Ryzen 7 5800X   | 2279      | 27708                    | 12.16 |
| AMD Ryzen 9 7900    | 4095      | 48121                    | 11.75 |
| AMD Ryzen 9 5900XT  | 3759      | 44069                    | 11.72 |
| AMD Ryzen 9 9900X   | 4889      | 54508                    | 11.15 |
| AMD Ryzen 7 5800XT  | 2524      | 28008                    | 11.1  |
| AMD Ryzen 7 9700X   | 3748      | 37131                    | 9.91  |
| AMD Ryzen 9 9950X   | 6889      | 65858                    | 9.56  |
| AMD Ryzen 9 7900X3D | 6139      | 50213                    | 8.18  |