from unittest.mock import patch

import pytest
from fastapi import HTTPException

from globoticket.api import get_event
from globoticket.models import DBEvent


# this @patch decorator will replace the get_dbevent identifier in globoticket.api
# with a mock object.
# return_value is what will be returned when the mocked function is called
# You can return a dict, a string, whatever you want.
@patch("globoticket.api.get_dbevent", return_value=DBEvent(product_code="Test"))
# mock_get_dbevent is the actual mock object that's created and assigned
# by the patch decorator
def test_get_event(mock_get_dbevent):
    """Return the event found in the database"""
    assert get_event(id=36, db="Fake db") is mock_get_dbevent.return_value
    # tests to make sure the function was called correctly
    # this does this by spying on the mock_get_dbevent object and asking it
    # how it was called
    mock_get_dbevent.assert_called_with(36, "Fake db")


@patch("globoticket.api.get_dbevent", return_value=None)
# we add an underscore in the function argument because the patch decorator
# will still try to pass the mocked object it creates to the function as an
# argument and will raise an error if we leave it empty. So putting an
# underscore there says that we do take an argument but we'll ignore it
def test_get_event_404(_):
    """Raise HTTPException when no event is found."""
    # we want an exception to be raised when we request for an event that doesn't
    # exist in the database
    with pytest.raises(HTTPException):
        get_event(id=0, db=None)


# todo continue from Integration Testing with TestClient
# https://app.pluralsight.com/course-player?clipId=8134ab65-78a1-49c8-92c4-19d229873d7b
