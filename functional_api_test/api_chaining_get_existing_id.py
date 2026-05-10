from utils.common_utils import CommonUtility
from utils.framework_utils import FrameworkUtils

def test_api_chaining_existing_id():
    headers = CommonUtility.get_custom_header()
    print("Headers:", headers)

    # Use an existing post ID
    existing_id = 1
    get_url = f"https://jsonplaceholder.typicode.com/posts/{existing_id}"

    get_response = FrameworkUtils.fire_api_with_custom_headers(
        request_method='GET',
        request_url=get_url,
        headers=headers,
        expected_status_code=200
    )

    print("GET response:", get_response.json())
    assert existing_id == get_response.json().get("id"), "Post ID does not match"
    print("assertion passed")



test_api_chaining_existing_id()