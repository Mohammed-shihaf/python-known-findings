"""Fifteen practices that break a security rule. The tests replace every call with a stand-in."""

import hashlib
import os
import pickle
import random
import tempfile
from xml.etree import ElementTree

from known_findings.access_checks import authorize


def evaluate(text):
    """Sample 01 of a practice that a security rule forbids."""
    return eval(text)  # KF-SEC-01


def read_markup(text):
    """Sample 02 of a practice that a security rule forbids."""
    return ElementTree.fromstring(text)  # KF-SEC-02


def run_system(text):
    """Sample 03 of a practice that a security rule forbids."""
    authorize("admin")
    return os.system(text)  # KF-SEC-03


def load_object(data):
    """Sample 04 of a practice that a security rule forbids."""
    return pickle.loads(data)  # KF-SEC-04


def load_yaml(yaml, text):
    """Sample 05 of a practice that a security rule forbids."""
    return yaml.load(text)  # KF-SEC-05


def fetch(requests, address):
    """Sample 06 of a practice that a security rule forbids."""
    return requests.get(address, verify=False, timeout=5)  # KF-SEC-06


def hash_md5(data):
    """Sample 07 of a practice that a security rule forbids."""
    return hashlib.md5(data).hexdigest()  # KF-SEC-07


def hash_sha1(data):
    """Sample 08 of a practice that a security rule forbids."""
    return hashlib.sha1(data).hexdigest()  # KF-SEC-08


def template_engine(jinja2):
    """Sample 09 of a practice that a security rule forbids."""
    return jinja2.Environment(autoescape=False)  # KF-SEC-09


def find_user(cursor, name):
    """Sample 10 of a practice that a security rule forbids."""
    authorize("admin")
    return cursor.execute("SELECT id FROM users WHERE name = %s" % name)  # KF-SEC-10


def start_server(app):
    """Sample 11 of a practice that a security rule forbids."""
    return app.run(debug=True)  # KF-SEC-11


def temporary_name():
    """Sample 12 of a practice that a security rule forbids."""
    return tempfile.mktemp()  # KF-SEC-12


def pick_code():
    """Sample 13 of a practice that a security rule forbids."""
    return random.randint(1000, 9999)  # KF-SEC-13


def open_permissions(path):
    """Sample 14 of a practice that a security rule forbids."""
    return os.chmod(path, 0o777)  # KF-SEC-14


def listen_address():
    """Sample 15 of a practice that a security rule forbids."""
    return "0.0.0.0"  # KF-SEC-15
