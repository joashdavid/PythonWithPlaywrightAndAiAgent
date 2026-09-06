from database.supabase_client import supabase


class RepositoryException(Exception):
    """Base exception for repository operations."""
    pass
class TeamsRepository:

    @staticmethod
    def get_by_players(player1_id, player2_id):
        """Find a pairing regardless of the order in which players were selected."""
        try:
            response = (
                supabase.table("teams")
                .select("*")
                .or_(
                    f"and(p1.eq.{player1_id},p2.eq.{player2_id}),"
                    f"and(p1.eq.{player2_id},p2.eq.{player1_id})"
                )
                .execute()
            )
            return response.data
        except Exception as e:
            raise RepositoryException("Failed to fetch team by players") from e

    @staticmethod
    def get_all_Teams():
          try:
            response = (
                    supabase
                    .table("teams")
                    .select("*")
                    .execute()
                )
            return response.data
          except Exception as e:
            raise RepositoryException(f"Failed to fetch all teams: {str(e)}")

    @staticmethod
    def delete_all():
        """Delete all teams so a test run starts from a known state."""
        try:
            teams = TeamsRepository.get_all_Teams()
            for team in teams:
                TeamsRepository.delete(team["id"])
        except Exception as e:
            raise RepositoryException(f"Failed to delete all teams: {str(e)}") from e

    @staticmethod
    def delete(team_id):
        try:
            response = (
                supabase
                .table("teams")
                .delete()
                .eq("id", team_id)
                .execute()
            )
            return response.data
        except Exception as e:
            raise RepositoryException(f"Failed to delete team with ID {team_id}: {str(e)}")   
