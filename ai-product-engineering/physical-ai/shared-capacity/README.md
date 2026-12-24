# Is coverage enough to serve demand?

All 2,429 populated areas in the StarThread France replay, including overseas areas, had an eligible satellite. The next question is how much capacity each area receives when others compete for it.

## Run the comparison

In a [StarThread](https://github.com/yannickYamo/starthread) checkout, use Node 22.22 and npm.

```sh
npm ci
npm run replay:france
```

Check the UTC instant and fleet fingerprint before comparing runs. In the original replay, the model met 44.7% of France’s requested traffic in isolation and 5.8% with neighbouring demand. In the shared run 86 areas received their full allocation, 19 received some and 2,324 received none. Area counts and traffic shares have different denominators.

## Apply it to your capacity plan

For an inference service, compare the same tenant's completed work against its requested work, first in isolation and then with competing tenants. Hold resources, scheduler, workload and time window fixed. Track the number of customers receiving no service alongside total throughput.

```text
resource | demand | served | served / requested | customers at zero | competing load | allocation rule
```

The StarThread values describe one simulated allocation. They cannot establish actual Starlink service or household speeds. Check [assumptions](https://github.com/yannickYamo/starthread/blob/main/docs/MODEL.md) before using a model to justify investment.

## Test a different allocation rule

In a toy network, two regions request 90 and 10 units from a shared link with 50 units available. Giving the larger region priority serves 50 and 0. Reserving five units for each before allocating the remainder to the larger region serves 45 and 5. Both deliver 50% of total demand. Only one keeps both regions connected.

Add a third column for the minimum useful allocation. If a service needs six units to function, five units still leave its customer unable to use it. Run the same check for a model endpoint with a deadline. Count responses that arrive in time to help alongside tokens per second.

This exercise changes the allocation policy. Keep it separate from the published France replay.

[Compare a depot constraint](../depot-capacity/README.md) · [All practices](../../README.md)
