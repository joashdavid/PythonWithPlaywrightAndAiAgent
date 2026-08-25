import re

from playwright.sync_api import Page, expect

from pages.players_page import PlayersPage
from utils.test_data import VALIDATION_PLAYER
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


def test_player_add_player_details(authenticated_page: Page) -> None:
    players = PlayersPage(authenticated_page)
    players.open()
    players.add_player()
    players.fill_player(VALIDATION_PLAYER.first_name, VALIDATION_PLAYER.last_name, VALIDATION_PLAYER.age)
    players.save()
    # Verify that the player was added successfully in database
    players_repo = PlayersRepository()
    player = players_repo.get_player_by_first_name(VALIDATION_PLAYER.first_name)
    assert player is not None, "Player was not added to the database"

def test_duplicate_player_details_error_details(authenticated_page: Page) -> None:
    players = PlayersPage(authenticated_page)
    players.open()
    players.add_player()
    players.fill_player(VALIDATION_PLAYER.first_name, VALIDATION_PLAYER.last_name, VALIDATION_PLAYER.age)
    players.save()
    players.validate_duplicate_player_details_error_message()

def test_player_delete_newly_added_player_details(authenticated_page: Page) -> None:
    players = PlayersPage(authenticated_page)
    players.open()
    players.delete_player_detail(VALIDATION_PLAYER.first_name)
    # Verify that the player was deleted successfully in database
    players_repo = PlayersRepository()
    player = players_repo.get_player_by_first_name(VALIDATION_PLAYER.first_name)
    assert player is None, "Player was not deleted from the database"
