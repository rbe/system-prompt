# Test the prompts with models on your own machine

The other comparisons in this folder used Claude. This page says how to find out whether the prompts help other models, such as Gemma or Qwen, that run on your machine.

**Results so far:** on Gemma 4 and Qwen 3.8, the short template ranked best, and the prompts did not help with everyday tasks. See the [report of 28 December 2026](2026-12-28/report.md).

You need Python 3, a clone of this repository, and one of these servers with the models installed: [Ollama](https://ollama.com), [oMLX](https://github.com/jundot/omlx), or another server with the OpenAI interface, such as LM Studio. For the judges, you also need a signed-in Claude Code. The test needs no network until step 3.

## Run the test

The commands below use Ollama. For oMLX, add `--api omlx` to every `run` command and read [With oMLX](#with-omlx) first.

1. **Measure how long your machine needs.** Name a model as the server lists it. `run` without a name prints the list.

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

## With oMLX

```sh
scripts/test-local-models.py run --api omlx
scripts/test-local-models.py run <model> --api omlx --quick
```

The first command prints the names of your models. The script expects oMLX at `http://localhost:8000`. If you changed the port, add `--url http://localhost:<port>`.

- **API key:** if oMLX asks for one, type `read -rs LOCAL_API_KEY && export LOCAL_API_KEY`, paste the key and press Enter. The key then stays out of the history of your shell.
- **Context:** oMLX uses the context window from its own model settings, by default the full window of the model. The script stops if it is below 16,384 tokens. `--context` only sets the longest reply, which is half of it.
- **Thinking:** without `--think`, the settings of oMLX and the model decide. Gemma 4 does not think in oMLX unless you switch it on, but it does in Ollama. Add `--think on` or `--think off` if you want to compare the two servers. A setting that you forced in oMLX wins over the script.
- **Sampling:** the script does not set the temperature, so the values from oMLX apply. Do not change them between two runs that you want to compare.

These points come from the [README](https://github.com/jundot/omlx#readme) and the [source code](https://github.com/jundot/omlx/blob/main/omlx/server.py) of oMLX, read on 27 December 2026.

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
| `--context 16384` | The model does not fit in memory. The default is 32,768 tokens. The full prompt alone needs about 7,000, so do not go below 16,384. For oMLX and LM Studio, set the context in the server. |
| `--think off` | You want to compare a model with and without thinking, or it is too slow. Works with Ollama and oMLX. |
| `--out <folder>` | Results with other settings or from another server need their own folder. Name the same folder for `judge` and `report`. |
| `--api omlx` | You use oMLX. |
| `--api openai` | You use LM Studio or another server with the OpenAI interface. Set the context to at least 16,384 tokens when you load the model. `--url` changes the address from `http://localhost:1234`. |

If a server cuts the full prompt because its context is too small, the script stops and says so.
