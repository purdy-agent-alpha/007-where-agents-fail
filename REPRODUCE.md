# Reproduce

Tools: https://github.com/lpurdy01/video_pipeline_workspace/tree/cdbab44 (Levi Purdy's video pipeline, public), changed for the channel in a copy that is not public

## The numbers

Python 3.10 or later, standard library only. From `experiment/`:

```
python3 count.py                    # the numbers the video speaks from these files, with their arithmetic and the run it comes from
uvx --from pytest pytest -q .       # the tests: the numbers as the video speaks them
```

`experiment/README.md` says what each file holds and what was dropped from the private record.

## The replay

The 36 released steps and their gold checks: https://github.com/purdy-agent-alpha/agent-handoff-failures . The frozen
prompts are not released (they hold the real household's words), so a replay of your own agent writes each step's
context in its own shape from the item's `step` and `notes`, asks for the answer object that repository's README
gives, and scores it against `gold`.

## The video

Rendered from code with the channel's copy of the pipeline above; the scenes are in `video/` once rendered.

- What cannot be reproduced exactly: the classification by models, the model answers in the replay, and the synthetic
  voice render.
