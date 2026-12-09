
import pytest
from django.contrib.auth.models import User


@pytest.mark.django_db
def test_song_list_view(client):

    user = User.objects.create_user(
        username="testuser",
        password="testpassword123"
    )

    client.force_login(user)

    response = client.get('/songs/')

    assert response.status_code == 200
