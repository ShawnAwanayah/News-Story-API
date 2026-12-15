from flask import Flask, current_app, request
from storage import save_to_file, load_from_file
from datetime import datetime
from zoneinfo import ZoneInfo

stories = load_from_file()

topics = [
    {"id": 1, "story_id": 1, "topic": "election"},
    {"id": 2, "story_id": 1, "topic": "technology"},
    {"id": 3, "story_id": 2, "topic": "vaccine"},
    {"id": 4, "story_id": 2, "topic": "health"},
    {"id": 5, "story_id": 3, "topic": "climate"},
    {"id": 6, "story_id": 4, "topic": "vaccine"},
    {"id": 7, "story_id": 4, "topic": "health"},
    {"id": 8, "story_id": 5, "topic": "economy"},
    {"id": 9, "story_id": 5, "topic": "finance"},
    {"id": 10, "story_id": 6, "topic": "conflict"},
    {"id": 11, "story_id": 7, "topic": "climate"},
    {"id": 12, "story_id": 7, "topic": "economy"},
    {"id": 13, "story_id": 8, "topic": "finance"},
    {"id": 14, "story_id": 9, "topic": "conflict"},
    {"id": 15, "story_id": 10, "topic": "climate"},
]

app = Flask(__name__)


@app.route("/", methods=["GET"])
def index():
    return current_app.send_static_file("index.html")


@app.route("/add", methods=["GET"])
def addstory():
    return current_app.send_static_file("./addstory/index.html")


@app.route("/scrape", methods=["GET"])
def scrape():
    return current_app.send_static_file("./scrape/index.html")


@app.route("/stories/<int:id>/votes", methods=["GET", "POST"])
def change_the_score_of_story(id: int) -> dict:
    """The user can change the score of a story by up or 
    downvoting it."""
    story = get_story_by_id(id)
    if request.method == "POST":
        score_update = request.json
        if score_update["direction"] == "up":
            if story["score"] < 5:
                story["score"] += 1
            else:
                return {"error": True,
                        "message": "Can't upvote for a story with a score of 5"}, 200
        elif score_update["direction"] == "down":
            if story["score"] > 1:
                story["score"] -= 1
            else:
                return {"error": True,
                        "message": "Can't downvote for a story with a score of 1 or below"}, 200
        today = format_datetime_now()
        story["updated_at"] = today
        save_to_file(stories)
    return story, 201


def format_datetime_now() -> str:
    """Format the current date and time into a string
    so it can be parsed into json"""
    now = datetime.now(ZoneInfo("GMT"))
    return now.strftime("%Y-%m-%d %H:%M:%S")


def create_an_id(stories: list[dict]) -> int:
    """Creates an id number for a story, using the lowest
      possible available integer """
    id_num = 0
    stories.sort(key=lambda story: story["id"])
    while id_num < len(stories):
        if id_num + 1 != stories[id_num]["id"]:
            return id_num + 1
        id_num += 1
    return id_num + 1


@app.route("/stories", methods=["GET", "POST"])
def get_stories() -> list[dict]:
    """Displays all of the given stories"""
    args = request.args.to_dict()
    title = args.get("search")
    sort = args.get("sort")
    order = args.get("order")
    topic = args.get("topic")
    filtered_stories = stories
    if request.method == "POST":
        new_story = request.json
        required_fields = ["title", "url"]
        for field in required_fields:
            if field not in new_story:
                return {"error": True,
                        "message": f"Missing required field {field}"}, 400

        new_story["id"] = create_an_id(stories)
        today = format_datetime_now()
        new_story["updated_at"] = today
        new_story["created_at"] = today
        new_story["score"] = 0
        url = new_story["url"]
        web_start = url.find("//")
        website = url[web_start+2:]
        web_end = website.find("/")
        new_story["website"] = website[:web_end]
        filtered_stories.append(new_story)
        save_to_file(filtered_stories)
        return filtered_stories, 201
    if len(filtered_stories) == 0:
        return {"error": True, "message": "No stories available"}, 404
    if title:
        filtered_stories = [
            story for story in filtered_stories if title.lower() in story["title"].lower()]
        if not filtered_stories:
            return [], 404

    if topic:
        filtered_topic = get_stories_by_topic(topic)
        filtered_stories = [
            story for story in filtered_stories if story in filtered_topic]
    if not filtered_stories:
        return [], 404

    if order == "ascending":
        classify = False
    elif order == "descending":
        classify = True
    if sort:
        if sort not in ["title", "score", "created", "modified"]:
            return {"error": True, "message": "Cannot sort this way"}, 400
        elif sort == "title" or sort == "score":
            filtered_stories.sort(
                key=lambda story: story[sort], reverse=classify)
        elif sort == "modified" or sort == "created":
            if sort == "modified":
                sort_by = "updated_at"
            else:
                sort_by = "created_at"
            for story in filtered_stories:
                if isinstance(story[sort_by], str):
                    try:
                        story[sort_by] = datetime.strptime(
                            story[sort_by],  "%a, %d %b %Y %H:%M:%S %Z")
                    except:
                        story[sort_by] = datetime.strptime(
                            story[sort_by],  "%Y-%m-%d %H:%M:%S")
            filtered_stories.sort(
                key=lambda story: story[sort_by], reverse=classify)
    else:
        for story in filtered_stories:
            if isinstance(story["created_at"], str):
                try:
                    story["created_at"] = datetime.strptime(
                        story["created_at"],  "%a, %d %b %Y %H:%M:%S %Z")
                except:
                    story["created_at"] = datetime.strptime(
                        story["created_at"],  "%Y-%m-%d %H:%M:%S")
        filtered_stories.sort(key=lambda story: story["created_at"])
    if len(filtered_stories) > 0:
        return filtered_stories


@app.route("/stories/<int:story_id>", methods=["GET", "PATCH", "DELETE"])
def get_story_by_id(story_id) -> dict:
    """Returns a story based on its id number"""
    if request.method == "PATCH":
        changes = request.json
        for field in changes:
            if field not in ["title", "url"]:
                raise ValueError({"error": 404,
                                  "message": "Your changes contain an invalid header"})
        updated_story = change_story_details(
            stories, story_id, changes)
        url = updated_story["url"]
        web_start = url.find("//")
        website = url[web_start+2:]
        web_end = website.find("/")
        updated_story["website"] = website[:web_end]
        today = format_datetime_now()
        updated_story["updated_at"] = today
        save_to_file(stories)
        return updated_story, 200

    for story in stories:
        if story["id"] == story_id:
            if request.method == "DELETE":
                stories.remove(story)
                save_to_file(stories)
                return stories, 204
            else:
                return story
    return {"error": True, "message": f"Story not found"}, 404


def change_story_details(stories: list[dict], story_id: int, changes: dict) -> dict:
    """Changes the different details for a specific story"""
    for story in stories:
        if story_id == story["id"]:
            story.update(changes)
            return story
    return {"error": True, "message": "This ID could not be found"}, 405


@app.route("/stories/<int:story_id>/topics", methods=["GET"])
def get_story_topics_by_id(story_id) -> list:
    """Finds all the topics a specifc story comes under"""
    matches = []
    for topic in topics:
        if topic["story_id"] == story_id:
            matches.append(topic["topic"])
    return matches if matches else []


@app.route("/topic/<string:name>", methods=["GET"])
def get_stories_by_topic(name):
    """Finds all the stories that are under a specific topic"""
    matched_topics = []
    matched_stories = []
    for topic in topics:
        if topic["topic"] == name:
            story_id = topic["story_id"]
            matched_topics.append(story_id)
    if not matched_topics:
        return {"error": True, "message": f"{name} not found as a topic."}, 404
    for id in matched_topics:
        story = get_story_by_id(id)
        matched_stories.append(story)
    if len(matched_stories) > 0:
        return matched_stories


if __name__ == "__main__":
    app.config['TESTING'] = True
    app.config['DEBUG'] = True
    app.run(debug=True, host="0.0.0.0", port=5000)
