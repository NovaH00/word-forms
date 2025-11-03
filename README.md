# Word Forms

A simple program to get the forms of a word.

## Installation

This project uses [uv](https://astral.sh/uv) as a package manager. You can install it by following the instructions on their website.

## Install dependencies

To install dependencies using `uv`, just run:
```bash
uv sync
```

## Usage

To run the program, use the following command:

```bash
uv run src/main.py [word]
```

## Building

You can build the program using either of the following commands:

```bash
uv run build.py
```

or

```bash
make build
```

After build complete, you can find the executable in `./dist/`


*To clean the generated items:*
```bash
make clean
```


## Example

![Example of the program](images/example.png)
