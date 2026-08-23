from urllib import response

from database.supabase_client import supabase
import pprint
import uuid

class PlayersRepository:

    @staticmethod
    def get_all():
        response = (
            supabase
            .table("players")
            .select("*")
            .execute()
        )

        return response.data

    @staticmethod
    def get_by_id(player_id):
        response = (
            supabase
            .table("players")
            .select("*")
            .eq("id", player_id)
            .execute()
        )

        return response.data

    @staticmethod
    def get_by_first_name(first_name):
        response = (
            supabase
            .table("players")
            .select("*")
            .eq("first_name", first_name)
            .execute()
        )

        return response.data

    @staticmethod
    def create(player):
        if "id" not in player:
            player["id"] = str(uuid.uuid4())
        response = (
            supabase
            .table("players")
            .insert(player)
            .execute()
        )

        return response.data

    @staticmethod
    def delete(player_id):
        response = (
            supabase
            .table("players")
            .delete()
            .eq("id", player_id)
            .execute()
        )
        return response.data


    @staticmethod
    def get_player_by_first_name(first_name):
        response = (
        supabase
        .table("players")
        .select("*")
        .eq("first_name", first_name)
        .limit(1)
        .execute()
    )

        if not response.data:
            return None

        return response.data[0]
    
# if __name__ == "__main__":
#     player_details = PlayersRepository.get_all()
#     for player in player_details:
#         if player["first_name"] == "Test" and player["last_name"].startswith("Player"):
#             PlayersRepository.delete(player["id"])
#             print(f"Deleted player: {player['first_name']} {player['last_name']} (ID: {player['id']})")