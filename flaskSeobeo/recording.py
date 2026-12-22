from flaskSeobeo import app
from flaskSeobeo.database import db
from flaskSeobeo.model import Recording, Event
from sqlalchemy import select
from flask_login import LoginManager, login_user, logout_user, current_user
import time

def new_recording(name, cur_time):
    record = Recording(
        user_id = current_user.id,
        name = name,
        start_time = cur_time
    )
    db.session.add(record)
    db.session.commit()

    return record.id

def end_recording(record, cur_time):
	record.end_time = cur_time

def get_active_recordings():
	return list(filter(lambda x : x.end_time == None, current_user.recordings))


def finish_recording():
	cur_time = time.time_ns()
	for record in get_active_recordings():
		end_recording(record, cur_time)
	db.session.commit()


def start_recording(name):
	cur_time = time.time_ns()
	for record in get_active_recordings():
		end_recording(record, cur_time)

	db.session.commit()

	new_recording(name, cur_time)

def add_event(timestamp, type, data):
	# find which recording the user is in
	active_recordings = get_active_recordings()

	if not active_recordings:
		return


	# just use the last one
	rec = active_recordings[-1]

	q = db.session.query(Event.id).filter(
		Event.recording_id == rec.id,
		Event.timestamp == timestamp,
		Event.event_type == type,
		Event.event_data == data
	)
	if not (db.session.query(q.exists()).scalar()):

		event = Event(
			recording_id = rec.id,
			timestamp = timestamp,
			event_type = int(type),
			event_data = int(data)
		)

		db.session.add(event)
		db.session.commit()

def get_recording_file(rec_id):
	rec = (db.session.get(Recording, rec_id))
	events = sorted(list(rec.events), key=lambda x : x.timestamp)
	name = rec.name

	lines = [f"{(e.timestamp - rec.start_time) // 1000000} {e.event_type} {e.event_data}" for e in events]
	return ("\r\n".join(lines), name)

def get_recording_list():
	# find which recording the user is in
	active_recordings = get_active_recordings()

	if not active_recordings:
		return
	# just use the last one
	rec = active_recordings[-1]

	event_strings = [f"[{(e.timestamp - rec.start_time) // 1000000}, {e.event_type}, {e.event_data}]" for e in rec.events]

	return ("[" + ", ".join(event_strings) + "]")