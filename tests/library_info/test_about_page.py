import json
import re
from pathlib import Path

import pytest
from django.test import RequestFactory
from django.urls import resolve
from playwright.sync_api import expect, sync_playwright

HTTP_GOLDEN_PATH = (
    Path(__file__).resolve().parents[2] / '.migration/characterization/source/goldens/http.json'
)
HTTP_FIXTURE_PATH = Path(__file__).parent / 'fixtures/http.json'
HTTP_GOLDENS = json.loads(
    (HTTP_GOLDEN_PATH if HTTP_GOLDEN_PATH.exists() else HTTP_FIXTURE_PATH).read_text(
        encoding='utf-8'
    )
)
ABOUT_EDGE_GOLDENS = json.loads(
    (
        Path(__file__).resolve().parents[2]
        / '.migration/characterization/source/goldens/about-edges.json'
    ).read_text(encoding='utf-8')
)


def test_about_endpoint_matches_characterized_response(client):
    response = client.get('/about')
    expected = HTTP_GOLDENS['GET /about']['response']

    assert response.status_code == expected['status']
    assert response['Content-Type'] == expected['content_type']
    assert response.content.decode() == expected['body']


def test_about_routes_reject_non_get_requests(client):
    assert client.post('/about').status_code == 405
    assert client.post('/ui/about/').status_code == 405


@pytest.mark.parametrize(
    ('method', 'path', 'headers', 'exchange'),
    [
        ('get', '/about', {}, 'GET /about response headers'),
        ('get', '/about/', {}, 'GET /about/ response headers'),
        ('get', '/about', {'HTTP_ACCEPT': 'text/html'}, 'GET /about accepts HTML'),
        ('get', '/about', {'HTTP_ACCEPT': 'text/plain'}, 'GET /about rejects plain text'),
        ('head', '/about', {}, 'HEAD /about response headers'),
        ('head', '/about/', {}, 'HEAD /about/ response headers'),
    ],
)
def test_about_edge_responses_match_characterization(client, method, path, headers, exchange):
    response = getattr(client, method)(path, **headers)
    expected = ABOUT_EDGE_GOLDENS[exchange]['response']

    assert response.status_code == expected['status']
    if expected['content_type'] is not None:
        assert response['Content-Type'] == expected['content_type']
    else:
        assert 'Content-Type' not in response
    assert response.content.decode() == expected['body']
    if 'response headers' in exchange:
        for header in ('Content-Type', 'Content-Length'):
            assert response[header] == expected['headers'][header]


def test_about_head_view_returns_no_body_before_http_protocol_handling():
    response = resolve('/about').func(RequestFactory().head('/about'))
    expected = ABOUT_EDGE_GOLDENS['HEAD /about response headers']['response']

    assert response.content.decode() == expected['body']
    assert response['Content-Length'] == expected['headers']['Content-Length']


def test_about_options_describes_resource(client):
    response = client.options('/about')
    expected = ABOUT_EDGE_GOLDENS['OPTIONS /about']['response']

    assert response.status_code == expected['status']
    assert response['Content-Type'] == expected['content_type']
    assert response.content.decode() == re.sub(
        r'(?<=<resources base="http://)[^/]+', 'testserver', expected['body']
    )


@pytest.mark.django_db
def test_modern_about_page_shows_library_information_in_browser(live_server):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            page = browser.new_page()
            response = page.goto(f'{live_server.url}/ui/about/')

            assert response is not None
            assert response.status == 200
            expect(page.get_by_role('heading', name='About the Lending Library')).to_be_visible()
            expect(
                page.get_by_text(
                    'A neighborhood collection, kept in motion by the people who read it.'
                )
            ).to_be_visible()
            expect(page.get_by_text('Open Monday to Saturday, 9:00 to 18:00.')).to_be_visible()
            expect(page.get_by_text('Books are lent for 14 days.')).to_be_visible()
            expect(page.get_by_role('link', name='desk@lending-library.invalid')).to_have_attribute(
                'href', 'mailto:desk@lending-library.invalid'
            )
            expect(page.get_by_role('link', name='Loans')).to_have_attribute('href', '/ui/loans/')
        finally:
            browser.close()
