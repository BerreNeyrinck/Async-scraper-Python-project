import click

@click.group
def cli():
    pass


@click.command()
@click.argument('things',nargs=-1, type=int, required=True) #how to increase to inf??
def add(things):
    click.echo(sum(things))

cli.add_command(add)

if __name__ == "__main__":
    cli()

