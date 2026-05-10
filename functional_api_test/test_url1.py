# from config.api_config import ApiUrls
# from utils.common_utils import CommonUtility
# from req_res.requests.jsonplaceholder import JsonPlaceholder
# from utils.framework_utils import FrameworkUtils
#
# def test_url1():
#     get_user_url = "https://jsonplaceholder.typicode.com/posts"
#     print("get user url is:", get_user_url)
#     #
#     # get_post_id_url = ApiUrls.get_post_by_id("1")
#     # print("get post id url is:", get_post_id_url)
#
#     # print("testing headers"
#     header = CommonUtility.get_custom_header()
#     print("header is :", header)
#
#     print("testing title")
#     base_title = "sunt aut facere repellat provident occaecati excepturi optio reprehenderit"
#     title = CommonUtility.get_unique_title(base_title=base_title)
#     print("title is:", title)
#
#     # print("Getting JSON request")
#     json_req = JsonPlaceholder.CREATE_USER
#     print(json_req)
#     #
#     # json_req1 = JsonPlaceholder.UPDATE_USER
#     # print(json_req1)
#
#     # response = FrameworkUtils.fire_api_with_custom_headers(request_method='GET',request_url=get_user_url,headers=header)
#     # print("response is:", response.json())
#     # print("API call successful")
#
#     response = FrameworkUtils.fire_api_with_custom_headers(request_method='POST',
#                                                            request_url=get_user_url,
#                                                            headers=header,
#                                                            request_json=json_req,
#                                                            expected_status_code=201)
#     print("response is:", response.json())
#     print("API call successful")
#
# test_url1()