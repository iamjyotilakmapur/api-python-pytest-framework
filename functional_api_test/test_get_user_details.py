import allure
from pytest import mark
from utils.common_utils import CommonUtility
from utils.framework_utils import FrameworkUtils
from req_res.requests.jsonplaceholder import JsonPlaceholder


@allure.suite("User1 Service API")
class TestGETUserDetails:
    @mark.getuser
    @mark.user
    def test_get_user_details(self):
        get_user_url = "https://jsonplaceholder.typicode.com/posts"
        print("url is :", get_user_url)
        header = CommonUtility.get_custom_header()

        response = FrameworkUtils.fire_api_with_custom_headers(request_method='GET',
                                                               request_url=get_user_url,
                                                               headers=header)

        print(response.json())
        print("API Successful")

    @mark.createuser
    @mark.sanity
    @mark.smoke
    @mark.user
    def test_create_user_details(self):
        get_user_url = "https://jsonplaceholder.typicode.com/posts"

        header = CommonUtility.get_custom_header()

        json_req = JsonPlaceholder.CREATE_USER

        base_title = "sunt aut facere repellat provident occaecati excepturi optio reprehenderit"
        json_req['title'] = CommonUtility.get_unique_title(base_title=base_title)

        response = FrameworkUtils.fire_api_with_custom_headers(request_method='POST',
                                                               request_url=get_user_url,
                                                               headers=header,
                                                               request_json=json_req,
                                                               expected_status_code=201)

        print(response.json())
        print("API Successful")