# You want to run your tests against different environments (like prod, qa, uat) without changing your test code.
# You store the environment in a JSON file (endpoints.json) so your tests know which URLs to use.

import pytest
import json

#Adding a custom option to pytest
#--host is a command-line option you can pass to pytest.
#pytest -s -v --host=qa
# If you don’t pass --host, it will default to prod.
# parser.addoption just tells pytest: “Hey, I want this extra option."
def pytest_addoption(parser):
    parser.addoption("--host", action="store", default = "prod")

#Updating the JSON file
def update_env(config):
    with open ("/Users/jyotil/api_python_pytest_proj/config/endpoints.json","r+") as jsonFile:
        data = json.load(jsonFile) # read the current JSON content
        #jsonFile.truncate(0) # remove leftover old content
        data['environment']['env'] = config.getoption("--host").lower() #gets the environment you passed (qa, prod, etc.). # update the env value
        jsonFile.seek(0)  # go to the start of the file
        json.dump(data, jsonFile, indent=4) # write updated JSON
        jsonFile.truncate()


@pytest.hookimpl()
def pytest_configure(config): #pytest_configure is a special pytest hook.#Pytest automatically calls it before your tests run.
    update_env(config) #This ensures your endpoints.json is updated with the right environment before any test starts.

