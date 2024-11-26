## Playlist Federation

### The Issue

Playlists are a useful way to curate content and share curated lists of tracks. Currently, only local playlists are browsable in the pods. A user cannot add a playlist to their library/collection.

### Proposed Solution

Make playlists a federated object to allow them to be added to remote libraries/pods. Send playlist updates via federation activities.

### Feature Behavior

Users will be able to click on a "Follow playlist" button. The playlist content and the playlist itself will be added to the user's library section ("My library").

#### Backend

#### UserFollow

In the context of an user A following user B owner of Playlist B. The User A will receive an `Create` activity when User B create a playlist. `Update` activities with `PlaylistTrack` objects will be send to the Instance A service actor.

#### Adding a playlist to a library

Adding a playlist to a user library is an ActivityPub `Like`.

#### Frontend

- Add a "Follow" button that will call an ActivityPub follow request on the playlist actor.
- Update the playlist request in the "My library/Playlist" section to include followed playlist on top of owned playlist.
- Make a visual distinction between owned and followed playlist in this page (optional)

### Availability

- [ ] Admin panel
- [x] App frontend
- [ ] CLI

### Open Questions

- Frontend design: There isn't any space for followed content in the UI (either for user or playlist follow). A dedicated page could be created. At least a feed page should be create that regroup followed content update (user and playlist follows activities)

### Minimum Viable Product

### Next Steps

- Add playlist update activities to notifications.
- Create a frontend thread with Update Playlist activities
- Update the federation search to include Playlist objects
