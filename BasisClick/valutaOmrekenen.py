import click

@click.group
def cli():
    pass



@click.command()
@click.argument("val", type=float) 
@click.option("--rate", type=float, help="Percentage rate to apply")
def convert(val, rate):
    click.echo(val * rate)

cli.add_command(convert)


if __name__ == "__main__":
    cli()
