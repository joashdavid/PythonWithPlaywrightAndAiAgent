import re

from playwright.sync_api import Page, expect

from pages.players_page import PlayersPage
from utils.test_data import VALIDATION_PLAYER, unique_player
from database.repositories.players_repository import PlayersRepository


def test_players_page_displays_player_cards(authenticated_page: Page) -> None:
    players = PlayersPage(authenticated_page)
    players.open()
    players.expect_list()


def test_player_details_and_edit_dialog_open(authenticated_page: Page) -> None:
    players = PlayersPage(authenticated_page)
    players.open()
    players.view_first()

    expect(authenticated_page.get_by_role("heading", name="Player Details")).to_be_visible()
    expect(authenticated_page.get_by_role("heading", name="Tournament Stats")).to_be_visible()
    players.close_dialog()

    players.edit_first()
    expect(authenticated_page.get_by_role("heading", name="Edit Player")).to_be_visible()
    expect(authenticated_page.get_by_role("textbox", name="First Name")).to_be_visible()
    expect(authenticated_page.get_by_role("textbox", name="Last Name")).to_be_visible()
    expect(authenticated_page.get_by_role("spinbutton", name="Age")).to_be_visible()


def test_player_creation_requires_first_name(authenticated_page: Page) -> None:
    players = PlayersPage(authenticated_page)
    players.open()
    players.add_player()
    players.fill_player("", VALIDATION_PLAYER.last_name, VALIDATION_PLAYER.age)
    players.save()

    expect(authenticated_page.get_by_text("First name required", exact=True)).to_be_visible()


def test_player_delete_can_be_cancelled(authenticated_page: Page) -> None:
    players = PlayersPage(authenticated_page)
    players.open()
    player_name = players.first_player_name()
    players.delete_first()

    expect(authenticated_page.get_by_role("heading", name="Delete Player?")).to_be_visible()
    authenticated_page.get_by_role("button", name="Cancel").click()
    expect(authenticated_page.get_by_role("heading", name=player_name)).to_be_visible()


def test_player_add_player_details(authenticated_page: Page, cleanup_test_players) -> None:
    """Test adding a new player and verify in database."""
    test_player = unique_player()
    players = PlayersPage(authenticated_page)
    players.open()
    players.add_player()
    players.fill_player(test_player.first_name, test_player.last_name, test_player.age)
    players.save()

    # Verify UI feedback
    expect(authenticated_page.get_by_role("heading", name=test_player.first_name)).to_be_visible()

    # Verify database persistence
    db_player = PlayersRepository.get_by_first_name(test_player.first_name)
    assert db_player is not None, "Player was not added to the database"
    assert db_player["last_name"] == test_player.last_name, "Player last_name mismatch in database"
    assert db_player["age"] == test_player.age, "Player age mismatch in database"

    # Track for cleanup
    cleanup_test_players.append(db_player)


def test_duplicate_player_details_error(authenticated_page: Page, cleanup_test_players) -> None:
    """Test that duplicate player creation shows error message."""
    test_player = unique_player()
    players = PlayersPage(authenticated_page)
    players.open()

    # Create first player
    players.add_player()
    players.fill_player(test_player.first_name, test_player.last_name, test_player.age)
    players.save()

    # Verify first player was created in DB
    db_player = PlayersRepository.get_by_first_name(test_player.first_name)
    assert db_player is not None, "First player creation failed in database"
    cleanup_test_players.append(db_player)

    # Try to create duplicate
    players.add_player()
    players.fill_player(test_player.first_name, test_player.last_name, test_player.age)
    players.save()

    # Verify error message is shown
    players.validate_duplicate_player_details_error_message()


def test_player_delete_newly_added_player(authenticated_page: Page, cleanup_test_players) -> None:
    """Test deleting a player and verify removal from database."""
    test_player = unique_player()
    players = PlayersPage(authenticated_page)
    players.open()

    # Create player first
    players.add_player()
    players.fill_player(test_player.first_name, test_player.last_name, test_player.age)
    players.save()

    # Verify player was created in DB
    db_player = PlayersRepository.get_by_first_name(test_player.first_name)
    assert db_player is not None, "Player creation failed in database"

    # Delete the player
    players.delete_player_detail(test_player.first_name)

    # Verify player was deleted from database
    deleted_player = PlayersRepository.get_by_first_name(test_player.first_name)
    assert deleted_player is None, "Player was not deleted from the database"
