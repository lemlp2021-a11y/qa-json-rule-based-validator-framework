RULES = {
    "username": ["is_string", "non_empty"],
    "age": ["is_integer", "min_0", "max_100"],
    "email": ["is_string", "contains_at"],
}