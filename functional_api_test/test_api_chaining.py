from config.api_config import ApiUrls
from utils.common_utils import CommonUtility
from req_res.requests.jsonplaceholder import JsonPlaceholder
from utils.framework_utils import FrameworkUtils

def test_api_chaining():
    get_user_url = "https://jsonplaceholder.typicode.com/posts"
    print("get user url is:", get_user_url)

    header = CommonUtility.get_custom_header()
    print("header is :", header)

    json_req = JsonPlaceholder.CREATE_USER
    print(json_req)


    print("testing title")
    base_title = "sunt aut facere repellat provident occaecati excepturi optio reprehenderit"
    title = CommonUtility.get_unique_title(base_title=base_title)
    print("title is:", title)


    # response = FrameworkUtils.fire_api_with_custom_headers(request_method='GET',request_url=get_user_url,headers=header)
    # print("response is:", response.json())
    # print("API call successful")

    response = FrameworkUtils.fire_api_with_custom_headers(request_method='POST',
                                                           request_url=get_user_url,
                                                           headers=header,
                                                           request_json=json_req,
                                                           expected_status_code=201)

    print(response.json())
    print("API call successful")
    post_id = response.json().get("id")
    print("post id is:", post_id)

    GET_POST_ID_URL = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    print("get post id is:", GET_POST_ID_URL)

    response = FrameworkUtils.fire_api_with_custom_headers(request_method='GET',
                                                           request_url=GET_POST_ID_URL,
                                                           headers=header,
                                                           expected_status_code=404 )

    print(response.json())
    response_id = response.json().get("id")


test_api_chaining()


