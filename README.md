# basket-compare

Compare the cost of an entire shopping list at different shops.

Quantities and prices (cents per item) must be nonnegative integers. Shops missing a requested item are excluded.

## Run

Python 3.10 or newer, standard library only. From this folder:

```sh
python app.py example.json
python -m unittest -v
```

See [the sample input](example.json) and [expected report](expected.json). The tool reads one local file and prints JSON. Calculations are in `run` in [app.py](app.py).
