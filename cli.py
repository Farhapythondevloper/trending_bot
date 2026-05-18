import click
from bot.orders import place_order
from bot.validators import validate_order


@click.command()

@click.option("--symbol",required=True)
@click.option("--side",required=True)
@click.option("--type",required=True)
@click.option("--quantity",required=True)
@click.option("--price")

def run(
    symbol,
    side,
    type,
    quantity,
    price
):

    try:

        validate_order(
            type,
            price
        )

        result=place_order(
            symbol,
            side,
            type,
            quantity,
            price
        )

        print("\nOrder Summary")
        print("-"*30)

        print(
            f"Order ID:{result.get('orderId')}"
        )

        print(
            f"Status:{result.get('status')}"
        )

        print(
            f"Executed Qty:{result.get('executedQty')}"
        )

        print(
            f"Average Price:{result.get('avgPrice')}"
        )

    except Exception as e:

        print(
            f"Failed:{e}"
        )

if __name__=="__main__":
    run()