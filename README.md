## Implementation of a Birthday reminder


In this repository you can find a file named ```birthday.py``` that contains a small list of birthdays of famous people and a function ```return_birthday()``` that returns the birthday of a person. This function is used in the ```main.py``` file to test if "Albert Einstein" and "Alan Turing" are in the list. If you run the program, executing the main file with: ```python main.py``` it will give you the following result:

```
$ python main.py
Albert Einstein's birthday is 03/14/1879.
Sadly, we don't have Alan Turing's birthday.
```


## Credits:

Code is taken from the nice [practice Python](https://www.practicepython.org/) website from Michele Pratusevich and is released with a [CC-BY](https://www.practicepython.org/about/) license.

This is an edit to README.

Test push Elisa

Test push Martina

Modification to resolve my issue

This is a second commit

## Running the tests

The project includes a test suite in the `tests/` folder, written with Python's built-in `unittest` framework. It contains:
- a smoke test for `Person` and `VIPContact`;
- tests for the static validation methods `validate_name` and `validate_date`;
- a test for `BirthdayRegistry.from_csv`, which uses a temporary CSV file created in `setUp()` and deleted in `tearDown()`.

