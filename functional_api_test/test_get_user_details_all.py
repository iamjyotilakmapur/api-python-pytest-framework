import logging

import allure
from pytest import mark
from utils.common_utils import CommonUtility
from utils.framework_utils import FrameworkUtils
from req_res.requests.jsonplaceholder import JsonPlaceholder

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

@allure.suite("User Service API")
class TestGETUserDetails:

    @mark.getuser
    @mark.user
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("Test to verify get user by valid data")
    def test_get_user_details(self):
        get_user_url = "https://jsonplaceholder.typicode.com/posts"
        logger.info(f"url is  : {get_user_url}")
        header = CommonUtility.get_custom_header()
        logger.info(f"header is  : {header}")

        with allure.step("Get user details"):
            response = FrameworkUtils.fire_api_with_custom_headers(request_method='GET',
                                                                   request_url=get_user_url,
                                                                   headers=header)



        logger.info(f"response is  : {response}")
        logger.info(f"status code is  : {response.status_code}")

        #Attach response to allure
        allure.attach(response.text, name= "API Response", attachment_type=allure.attachment_type.JSON)


        assert response.status_code == 200, "API success"
        logger.info("Test Passed Successfully")



    @mark.getuser
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Test to verify get user by invalid auth data")
    def test_get_user_details_invalid_auth(self):
        get_user_url = "https://jsonplaceholder.typicode.com/posts"
        logger.info(f"url is  : {get_user_url}")

        header = CommonUtility.get_custom_header()
        header["Authorization"] = "wrong"
        logger.info(f"header is  : {header}")

        with allure.step("Get user details"):
            response = FrameworkUtils.fire_api_with_custom_headers(request_method='GET',
                                                                   request_url=get_user_url,
                                                                   headers=header)

        logger.info(f"Status Code: {response.status_code}")
        logger.info(f"Response: {response.text}")

        # Assert as usual
        assert response.status_code == 401, "Expected unauthorized"


