from uuid import uuid4

import pytest
from playwright.sync_api import APIRequestContext

from api.players_api import PlayersApi


@pytest.mark.api
def test_get_all_players(api_context: APIRequestContext):
    players_api = PlayersApi(api_context)

    response = players_api.get_all()

    assert response.status == 200, response.text()

    response_body = response.json()
    # print("Response Body:", response_body)  # Debugging line to print the response body
    assert isinstance(response_body, list)


# @pytest.mark.api
# def test_player_crud(api_context: APIRequestContext):
#     players_api = PlayersApi(api_context)
#     player_id = str(uuid4())

#     new_player = {
#         "id": player_id,
#         "first_name": "API",
#         "last_name": "Test Player",
#         "age": 30,
#     }

#     try:
#         # CREATE
#         create_response = players_api.create(new_player)

#         assert create_response.status == 201, create_response.text()

#         created_players = create_response.json()
#         assert len(created_players) == 1
#         assert created_players[0]["id"] == player_id
#         assert created_players[0]["first_name"] == "API"

#         # GET
#         get_response = players_api.get_by_id(player_id)

#         assert get_response.status == 200, get_response.text()

#         fetched_players = get_response.json()
#         assert len(fetched_players) == 1
#         assert fetched_players[0]["last_name"] == "Test Player"

#         # UPDATE
#         update_response = players_api.update(
#             player_id,
#             {
#                 "first_name": "Updated API",
#                 "age": 31,
#             },
#         )

#         assert update_response.status == 200, update_response.text()

#         updated_players = update_response.json()
#         assert len(updated_players) == 1
#         assert updated_players[0]["first_name"] == "Updated API"
#         assert updated_players[0]["age"] == 31

#     finally:
#         # CLEANUP
#         delete_response = players_api.delete(player_id)

#         assert delete_response.status == 200, delete_response.text()

#     # Confirm deletion
#     get_deleted_response = players_api.get_by_id(player_id)

#     assert get_deleted_response.status == 200
#     assert get_deleted_response.json() == []