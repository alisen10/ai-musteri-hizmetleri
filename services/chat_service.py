user_sessions = {}

def add_message_to_history(user_id, role, content):
    if user_id not in user_sessions:
        user_sessions[user_id] = []
    user_sessions[user_id].append({"role": role, "content": content})
    
    if len(user_sessions[user_id]) > 10:
        user_sessions[user_id] = user_sessions[user_id][-10:]

def get_history(user_id):
    return user_sessions.get(user_id, [])