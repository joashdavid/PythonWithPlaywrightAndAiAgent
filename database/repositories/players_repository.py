from database.supabase_client import supabase
import uuid


class RepositoryException(Exception):
    """Base exception for repository operations."""
    pass


class PlayersRepository:

    @staticmethod
    def get_all():
        try:
            response = (
                supabase
                .table("players")
                .select("*")
                .execute()
            )
            return response.data
        except Exception as e:
            raise RepositoryException(f"Failed to fetch all players: {str(e)}")

    @staticmethod
    def get_by_id(player_id):
        try:
            response = (
                supabase
                .table("players")
                .select("*")
                .eq("id", player_id)
                .execute()
            )
            return response.data
        except Exception as e:
            raise RepositoryException(f"Failed to fetch player by ID {player_id}: {str(e)}")

    @staticmethod
    def get_by_first_name(first_name):
        """Get player by first name. Returns first match or None if not found."""
        try:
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
        except Exception as e:
            raise RepositoryException(f"Failed to fetch player by first name '{first_name}': {str(e)}")

    @staticmethod
    def create(player):
        try:
            if "id" not in player:
                player["id"] = str(uuid.uuid4())
            response = (
                supabase
                .table("players")
                .insert(player)
                .execute()
            )
            return response.data
        except Exception as e:
            raise RepositoryException(f"Failed to create player: {str(e)}")

    @staticmethod
    def delete(player_id):
        try:
            response = (
                supabase
                .table("players")
                .delete()
                .eq("id", player_id)
                .execute()
            )
            return response.data
        except Exception as e:
            raise RepositoryException(f"Failed to delete player with ID {player_id}: {str(e)}")