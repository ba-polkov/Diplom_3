from helpers import create_random_email, create_random_name, create_random_password

class TextOnPage:
    TEXT_ON_ORDER_LIST = 'Лента заказов'
    
class CreateUserData:
    CREATE_USER_DATA = {'Ingredients': [
        '61c0c5a71d1f82001bdaaa73', '61c0c5a71d1f82001bdaaa6c',
        '61c0c5a71d1f82001bdaaa76', '61c0c5a71d1f82001bdaaa79'
    ]}
    
    CREATE_USER_DATA_AND_DELETE = {
        'email':create_random_email(),
        'password':create_random_password(),
        'name':create_random_name()
    }