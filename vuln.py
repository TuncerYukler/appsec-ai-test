def login(user):
    query = "SELECT * FROM users WHERE user='" + user + "'"
    return query
