from functional_api_test.functional_param import FunctionalParam


class ApiUrls:
    GET_USER = FunctionalParam.get_base_endpoint() + "/posts"

    @staticmethod
    def get_post_by_id(post_id):
        return FunctionalParam.get_base_endpoint() + f"/posts/{post_id}"