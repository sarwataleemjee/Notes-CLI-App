# Notes CLI App

A small command-line app for adding and listing notes labelled as `work` or
`personal`. Notes are stored in `notes.json` in the current working directory.

## Install

```shell
python -m pip install notes-cli-app
```

## Usage

```shell
notes-cli add "Prepare release" work
notes-cli list
notes-cli list --label work
```
