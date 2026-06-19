import ollama

from memory_manager import (
    store_memory,
    delete_memory,
    get_memories
)

# =====================================================
# AI IMPORTANCE SCORING
# =====================================================

def get_memory_importance(user_input):
    
    prompt = f"""

You are an AI memory evaluation system.

Your task is to decide whether a user's message
is worth storing as long-term memory.

IMPORTANT INFORMATION includes:
- personal identity
- goals
- deadlines
- preferences repeated over time
- important relationships
- health conditions
- work/study information
- permanent likes/dislikes
- future plans

UNIMPORTANT INFORMATION includes:
- random daily activities
- temporary actions
- casual conversation
- greetings
- what someone ate today
- one-time events
- filler text

SCORING RULES:

1-3:
Temporary or useless information.

4-6:
Possibly useful information.

7-10:
Very important long-term information.

Examples:

"I ate pasta yesterday"
→ 2

"My favorite food is pasta"
→ 6

"I am preparing for GRE exams"
→ 8

"My birthday is on July 10"
→ 9

//ONLY RETURN A NUMBER.
NO explanation.//

User message:
{user_input}

Importance Score:

"""

    response = ollama.chat(

        model="phi3",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    score_text = (
        response["message"]["content"]
        .strip()
    )

    try:
        score = int(score_text)

    except:
        score = 5

    score = max(1, min(score, 10))

    return score

def generate_response(user_input):

    lower_input = user_input.lower()

    # =================================================
    # DELETE MEMORY
    # =================================================

    if lower_input.startswith("forget"):

        memory_to_delete = (
            lower_input
            .replace("forget", "")
            .strip()
        )

        delete_memory(memory_to_delete)

        return {

            "response":
            f"🗑 Memory deleted: {memory_to_delete}",

            "needs_confirmation": False,

            "memory": None,

            "importance": None
        }

    # =================================================
    # GET STORED MEMORIES
    # =================================================

    memories = get_memories()

    memory_text = ""

    if memories:

        memory_text = "\n".join(
            [m[0] for m in memories]
        )

    # =================================================
    # CHATBOT PROMPT
    # =================================================

    prompt = f"""

You are a helpful and intelligent AI assistant.

RULES:
- Give short and direct answers.
- Do not create fake conversations.
- Do not invent stories.
- Maximum 4 sentences.
- Be conversational and natural.

Stored memories:
{memory_text}

User:
{user_input}

Assistant:

"""

    response = ollama.chat(

        model="phi3",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    bot_reply = (
        response["message"]["content"]
        .strip()
    )

    # =================================================
    # IMPORTANCE SCORE
    # =================================================

    importance_score = get_memory_importance(
        user_input
    )

    # =================================================
    # HIGH IMPORTANCE
    # =================================================

    if importance_score >= 7:

        store_memory(
            user_input,
            importance_score
        )

        return {

            "response":
            bot_reply +
            f"\n\n🧠 Memory stored automatically (Importance: {importance_score}/10)",

            "needs_confirmation": False,

            "memory": None,

            "importance": importance_score
        }

    # =================================================
    # MEDIUM IMPORTANCE
    # =================================================

    elif importance_score >= 4:

        return {

            "response":
            bot_reply +
            f"\n\n🤔 This may be useful memory (Importance: {importance_score}/10)",

            "needs_confirmation": True,

            "memory": user_input,

            "importance": importance_score
        }

    # =================================================
    # LOW IMPORTANCE
    # =================================================

    else:

        return {

            "response":
            bot_reply +
            f"\n\n🗑 Low importance information ignored (Importance: {importance_score}/10)",

            "needs_confirmation": False,

            "memory": None,

            "importance": importance_score
        }