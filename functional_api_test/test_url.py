from functional_api_test.functional_param import FunctionalParam


def test_url():
    url = FunctionalParam.get_base_endpoint()
    print("url is :", url)
    assert url is not None



