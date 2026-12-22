from flaskSeobeo import app
from flaskSeobeo.oauth import oauth
from flaskSeobeo.database import db
from flaskSeobeo.login import login_manager, user_authorize, user_logout, user_get_avatar_url
from flaskSeobeo.recording import start_recording, add_event, finish_recording, get_active_recordings, get_recording_file, get_recording_list
from io import BytesIO
from flask import render_template, request, redirect, url_for, send_file
from flask_login import login_required, current_user

@login_manager.unauthorized_handler
def unauthorized():
    return redirect(url_for('login'))

@app.route('/')
def ru_redirect():
    return redirect(url_for('ru'))

@app.route("/ru")
def ru():
    return render_template("ru.html")

@app.route("/login")
def login():
    redirect_uri = 'https://alexmashkovich.pythonanywhere.com/authorize'
    return oauth.yandex.authorize_redirect(redirect_uri)

@app.route("/authorize")
def authorize():
    token = oauth.yandex.authorize_access_token()
    resp = oauth.yandex.get('info', token=token)
    resp.raise_for_status()
    profile = resp.json()
    user_authorize(profile)
    return redirect(url_for('recordings'))

@app.route("/logout")
@login_required
def logout():
	finish_recording()
	user_logout()
	return redirect(url_for('ru'))

@app.route("/recordings", methods=["GET", "POST"])
@login_required
def recordings():
	if request.method == "GET":
		return render_template(
			"recordings.html",
			avatar_url=user_get_avatar_url(),
			username=current_user.login,
			recordings=current_user.recordings)

	# post. add new recording
	data = request.form
	start_recording(data['name'])

	return redirect(url_for('event_recorder'))

@app.route("/event_recorder")
@login_required
def event_recorder():
	active_recordings = get_active_recordings()
	if not active_recordings:
		return redirect(url_for('recordings'))

	return render_template("event.html",
			recording_name=active_recordings[-1].name,
			base_timestamp=active_recordings[-1].start_time,
			event_list=get_recording_list(),
			avatar_url=user_get_avatar_url(),
			username=current_user.login)

@app.route("/event", methods = ['POST'])
@login_required
def event():
	if not (request.is_json):
		return

	data = request.json
	add_event(data['timestamp'], data['event_type'], data['event_data'])
	return {"data": data, "ack": "ack"}

@app.route("/finish", methods = ['POST'])
@login_required
def finish():
	finish_recording()
	return redirect(url_for('recordings'))

# create download function for download files
@app.route('/transcript/<rec_id>')
@login_required
def download_transcript(rec_id):
	recData, recName = get_recording_file(rec_id)
	return send_file(BytesIO(bytes(recData, encoding='utf-8')), download_name=f"{recName}_transcript.txt", as_attachment=True)
