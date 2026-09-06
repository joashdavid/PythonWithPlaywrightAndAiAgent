from urllib.parse import quote

from playwright.sync_api import APIRequestContext, APIResponse


class PlayersApi:
    def __init__(self, api_context: APIRequestContext):
        self.api_context = api_context
        self.endpoint = "/rest/v1/players"

    def get_all(self) -> APIResponse:
        return self.api_context.get(
            self.endpoint,
            params={"select": "*"},
        )

    def get_by_id(self, player_id: str) -> APIResponse:
        return self.api_context.get(
            self.endpoint,
            params={
                "select": "*",
                "id": f"eq.{player_id}",
            },
        )

    def create(self, player: dict) -> APIResponse:
        return self.api_context.post(
            self.endpoint,
            data=player,
            headers={"Prefer": "return=representation"},
        )

    def update(self, player_id: str, player: dict) -> APIResponse:
        encoded_id = quote(player_id, safe="")

        return self.api_context.patch(
            f"{self.endpoint}?id=eq.{encoded_id}",
            data=player,
            headers={"Prefer": "return=representation"},
        )

    def delete(self, player_id: str) -> APIResponse:
        encoded_id = quote(player_id, safe="")

        return self.api_context.delete(
            f"{self.endpoint}?id=eq.{encoded_id}",
            headers={"Prefer": "return=representation"},
        )