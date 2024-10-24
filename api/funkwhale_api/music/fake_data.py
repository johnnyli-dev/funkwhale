"""
Populates the database with fake data
"""

import logging
import random

import factory

from funkwhale_api.cli import users
from funkwhale_api.federation import factories as federation_factories
from funkwhale_api.history import factories as history_factories
from funkwhale_api.music import factories as music_factories
from funkwhale_api.users import models, serializers

logger = logging.getLogger(__name__)


def create_data(count=25, super_user=False):
    if super_user:
        try:
            super_user = users.handler_create_user(
                username="y",
                password="funkwhale",
                email="eat@the.rich",
                is_superuser=True,
                is_staff=True,
                upload_quota=None,
            )
        except serializers.ValidationError as e:
            for field, errors in e.detail.items():
                if "A user with that username already exists" in errors[0]:
                    print(
                        "Warning : Superuser created with username y and password funkwhale"
                    )
                    super_user = models.User.objects.get(username="y")
                    break
                else:
                    raise e
    acs = music_factories.ArtistCreditFactory.create_batch(size=count)

    for ac in acs:
        print("Creating data for", ac.artist)
        albums = music_factories.AlbumFactory.create_batch(
            artist_credit=ac, size=random.randint(1, 5)
        )
        for album in albums:
            uploads = music_factories.UploadFactory.create_batch(
                track__album=album,
                size=random.randint(3, 18),
                playable=True,
                in_place=True,
                library__actor=(
                    super_user.actor
                    if super_user
                    else factory.SubFactory(federation_factories.MusicLibraryFactory)
                ),
            )
            for upload in uploads:
                history_factories.ListeningFactory(
                    track=upload.track, actor=upload.library.actor
                )


if __name__ == "__main__":
    create_data()
