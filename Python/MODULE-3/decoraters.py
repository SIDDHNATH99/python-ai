user1 = {"name" : 'sid', "is_admin" : True}
user2 = {"name" : 'sid2', "is_admin" : False}

## created decorater to perform actual login access check
def login_check(func):
    def wrapper(*args, **kwargs):
        
        creds = kwargs

        if not creds['user']['is_admin']:
            return "User has no access"
        
        return func(**kwargs)

    return wrapper

## applied decorater to check user access
@login_check
def dashboard(user):
    print(f"welcome user - {user}")
    return "function executed"

## calling function
print(dashboard(user=user1))
print(dashboard(user=user2))