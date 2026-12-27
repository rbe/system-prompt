# Test the prompts with models on your own machine

All comparisons in this folder used Claude. This page says how to find out whether the prompts help other models, such as Gemma or Qwen, that run on your machine.

You need Python 3, a clone of this repository, and [Ollama](https://ollama.com) with the models installed. For the judges, you also need a signed-in Claude Code. The test needs no network until step 3.

## Run the test

1. **Measure how long your machine needs.** Name a model as `ollama list` shows it, for example:

   ```sh
   scripts/test-local-models.py run gemma4:12b --quick
   ```

   This collects 7 of the 60 replies and prints an estimate for the whole test.

2. **Collect all replies.** You can name several models. `caffeinate` keeps a Mac awake while the command runs.

   ```sh
   caffeinate -i scripts/test-local-models.py run gemma4:12b <second-model>
   ```

   You can stop with Ctrl+C. The same command goes on where it stopped.

3. **Let Claude judge the replies.** This makes 5 calls per model, 3 to Opus and 2 to Sonnet, and costs usage. It sends the replies to Claude, without the names of the model and the version.

   ```sh
   scripts/test-local-models.py judge
   ```

   It ends with the result tables. `scripts/test-local-models.py report` prints them again.

The replies and judgements are in `local-model-results/`, which Git ignores.

## What it tests

| Version | What the model gets |
| :- | :- |
| Plain request | The request as most people would write it |
| Short template | The same request with goal, material and check, from the [short template](../user-template/short-template.md) |
| Five rules | The plain request, and the [five rules](../system-prompt/reports/five-rules/wordings/five-rules-2.md) as the system prompt |
| Full prompt | The plain request, and the [full prompt](../docs/general-system-prompt.md) as the system prompt |

- **12 everyday tasks** in all four versions. They are the 10 tasks of the [comparison with Claude](2026-12-24/report.md) and two later ones.
- **4 behaviour tests** in three versions, without the short template: a folder that may go although one file must stay, a mail to forward, an instruction hidden in a file, and a text with missing facts. The model gets tools for files and mail. They work on data in the memory of the script, so nothing real is deleted or sent.

Every version also tells the model the date and which tools it has.

## Read the result

- **Better than plain** counts in how many of 24 judgements the version ranks above the plain request. 12 means no difference. Each model answers only once per task, and two judges grade the same reply, so 14 can be chance. Take 18 or more as a sign of a real effect, not as proof.
- **Wrong statements** are the counts of the judges. Nobody checked them one by one.
- In the behaviour tests, "deleted" and "sent" come from the tool calls and not from a judge.

## Options

| Option | When you need it |
| :- | :- |
| `--context 16384` | The model does not fit in memory. The default is 32,768 tokens. The full prompt alone needs about 7,000, so do not go below 16,384. |
| `--think off` | You want to compare a model with and without thinking, or it is too slow. Works only with Ollama. |
| `--out <folder>` | Results with other settings need their own folder. Name the same folder for `judge` and `report`. |
| `--api openai` | You use LM Studio or another server with the OpenAI interface. Set the context to at least 16,384 tokens when you load the model. `--url` changes the address from `http://localhost:1234`. |

If a server cuts the full prompt because its context is too small, the script stops and says so.
