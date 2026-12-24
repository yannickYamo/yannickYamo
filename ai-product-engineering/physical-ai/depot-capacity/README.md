# Would you buy more power or change dispatch first?

On an East Oakland parcel, the model tested vehicle counts in increments of 50. Calling vehicles in only when a charger was available supported 650 in the study, versus 550 under a battery threshold. The grid connection stayed fixed.

## Inspect the evidence

Inspect the service criteria and compare the policy screen with the separate 675-vehicle estimate. The proposed 600-vehicle plan allows for higher road energy use. Change that assumption before using the estimate to choose a site.

[Primary source](https://github.com/yannickYamo/depot-twin/blob/main/README.md) · [Further reading](https://github.com/yannickYamo/depot-twin/blob/main/README.md#the-three-decisions)

## The product decision

A change in scheduling can alter when a capital commitment is worthwhile. Ask about service shortfalls, downtime, lead time and demand before pricing the option. This independent public-data study is not a utility commitment or Waymo operating result.

## Copy into your review

```text
dispatch policy | served rides | queue delay | energy per trip | peak draw | cost per mile | limiting assumption
```

## Would a better forecast change dispatch?

Over 26 weeks of Chicago rides, the trained model’s hour-ahead error was 5.9%. The same hour last week scored 8.6% and a pretrained model scored 5.4%. The forecast-driven schedule reduced energy cost at the planned fleet without adding rides. At 500 vehicles a clock rule bought cheaper energy still.

I’d hold the dispatch policy fixed and swap only the forecast. Then I’d keep the forecast fixed and swap the scheduling rule. Use identical ride days and prices. Compare unserved rides first, then energy spend per served ride. Include the cost of running the prediction service.

If the depot has enough idle charging time, a more accurate prediction may rarely change a charging decision. Test a constrained day separately and count how often the actions actually differ.

[Depot Twin forecast study](https://github.com/yannickYamo/depot-twin/blob/main/docs/ML.md)

[Back to the collection](../../README.md)
