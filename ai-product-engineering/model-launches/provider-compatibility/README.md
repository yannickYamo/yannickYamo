# Did the model change or did the request fail?

A writing workflow depends on the adapter, endpoint, model and request settings. When a release fails, keeping only the model name destroys information needed to diagnose it. Atelier tests the exact binding and records where provider identity remains unknown.

## Inspect the evidence

Inspect the deliberately impossible completion budget. A truncated structured answer must fail before being saved as evidence. Then find the test where the provider reports no resolved version. An unchanged request cannot establish an unchanged backend.

[Primary source](https://github.com/yannickYamo/atelier/blob/main/core/inference/provider-conformance.ts) · [Further reading](https://github.com/yannickYamo/atelier/blob/main/tests/atelier-model-agnostic.test.ts)

## The product decision

Hold migration on an invalid response. Preserve a minimal failing request, provider metadata and stopping reason. Scripted tests establish client behaviour. A live claim needs a dated run on that endpoint.

## Copy into your review

```text
endpoint | adapter revision | requested model | reported model | probe | observed outcome | fallback
```

## Isolate the change

Replay a minimal synthetic request across the four combinations below. Freeze the tool schema, input, budget and region. Save the actual serialized request after the adapter transforms it.

| | Current model | New model |
| --- | --- | --- |
| Current adapter | Establish a passing control | Test model compatibility |
| Updated adapter | Detect client changes | Test the proposed release |

If both updated-adapter cells fail, compare their outbound fields with the passing control first. If only the bottom right fails, investigate the interaction. If a model cannot run on an endpoint, record an unsupported combination. A missing cell limits the diagnosis.

Run one plain completion and one required tool call. A successful chat response alone cannot qualify an agent workflow. Publish the supported combinations with a known fallback and rerun the probes after a provider version changes.

[Back to the collection](../../README.md)
