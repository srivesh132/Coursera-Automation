"""Standalone runner equivalent to the original script: runs all three scenarios in one browser session."""
from playwright.sync_api import sync_playwright

from config.settings import (
    DEFAULT_TIMEOUT,
    ENTERPRISE_FORM_DATA,
    HEADLESS,
    LANGUAGE_SEARCH_URL,
    SEARCH_TERM,
    SLOW_MO,
)
from pages.enterprise_page import EnterprisePage
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage


def print_first_two_web_courses(page):
    print("\n========== WEB DEVELOPMENT COURSES ==========")
    home = HomePage(page)
    home.open()
    home.search(SEARCH_TERM)

    results = SearchResultsPage(page)
    results.apply_level_beginner()
    results.apply_language_english()

    for index in (1, 2):
        course = results.open_course(index)
        print(f"\nCourse {index}")
        print("Name :", course.get_name())
        print("Duration :", course.get_duration())
        if index == 2:
            print("Rating :", course.get_rating())
        course.screenshot(f"course_{index}")
        course.close()
        page.bring_to_front()


def language_learning(page):
    print("\n========== LANGUAGE LEARNING ==========")
    results = SearchResultsPage(page)
    results.open(LANGUAGE_SEARCH_URL)
    results.wait(5000)
    results.open_language_filter()
    languages = results.get_language_options()
    print(len(languages))
    for lang in languages:
        print(lang)
    results.screenshot("language_learning")


def enterprise_form(page):
    print("\n========== ENTERPRISE FORM ==========")
    home = HomePage(page)
    home.open()
    home.wait(5000)
    home.go_to_enterprise()

    enterprise = EnterprisePage(page)
    enterprise.fill_form(ENTERPRISE_FORM_DATA)
    enterprise.trigger_email_validation()
    print("\nEMAIL VALIDATION ERROR:")
    print(enterprise.get_email_error())
    enterprise.screenshot("enterprise_error")


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS, slow_mo=SLOW_MO)
        context = browser.new_context(viewport={"width": 1366, "height": 768})
        page = context.new_page()
        page.set_default_timeout(DEFAULT_TIMEOUT)

        print_first_two_web_courses(page)
        language_learning(page)
        enterprise_form(page)

        print("\nAssignment Completed Successfully")
        browser.close()


if __name__ == "__main__":
    main()
