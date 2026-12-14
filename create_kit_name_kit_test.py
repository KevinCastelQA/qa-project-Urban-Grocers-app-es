import sender_stand_request
import data


def get_kit_body(kit_name):
    current_body = data.kit_body.copy()
    current_body["name"] = kit_name
    return current_body


def get_new_user_token():
    user_response = sender_stand_request.post_new_user(data.user_body)
    return user_response.json()["authToken"]


def positive_assert(kit_body):
    response = sender_stand_request.post_new_client_kit(kit_body, get_new_user_token())
    assert response.status_code == 201
    assert response.json()["name"] == kit_body["name"]


def negative_assert_code_400(kit_body):
    response = sender_stand_request.post_new_client_kit(kit_body, get_new_user_token())
    assert response.status_code == 400


def test_1_kit_name_with_1_letter():
    new_kit_body = get_kit_body("a")
    positive_assert(new_kit_body)


def test_2_kit_name_with_511_letters():
    name_511 = (
        "Abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabc"
    )
    new_kit_body = get_kit_body(name_511)
    positive_assert(new_kit_body)


def test_3_kit_name_with_0_letters():
    new_kit_body = get_kit_body("")
    negative_assert_code_400(new_kit_body)


def test_4_kit_name_with_512_letters():
    name_512 = (
        "Abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
        "abcdabcdabcdabcdabcdabcdabcdabcd"
    )
    new_kit_body = get_kit_body(name_512)
    negative_assert_code_400(new_kit_body)


def test_5_kit_name_with_special_characters():
    new_kit_body = get_kit_body("\"№%@\",")
    positive_assert(new_kit_body)


def test_6_kit_name_with_spaces():
    new_kit_body = get_kit_body(" A Aaa ")
    positive_assert(new_kit_body)


def test_7_kit_name_with_numbers():
    new_kit_body = get_kit_body("123")
    positive_assert(new_kit_body)


def test_8_kit_without_name():
    new_kit_body = data.kit_body.copy()
    new_kit_body.pop("name")
    negative_assert_code_400(new_kit_body)


def test_9_kit_name_as_number():
    new_kit_body = get_kit_body(123)
    negative_assert_code_400(new_kit_body)