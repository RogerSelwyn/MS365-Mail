"""Mail utilities processes."""

import os
from pathlib import Path
import warnings
import zipfile

from bs4 import BeautifulSoup, MarkupResemblesLocatorWarning

from homeassistant.core import HomeAssistant

from ..const import DATETIME_FORMAT
from .const_integration import (
    ATTR_ATTACHMENTS,
    ATTR_MESSAGE_IS_HTML,
    ATTR_PHOTOS,
    ATTR_ZIP_ATTACHMENTS,
    ATTR_ZIP_NAME,
)

warnings.filterwarnings("ignore", category=MarkupResemblesLocatorWarning)


async def async_clean_html(hass: HomeAssistant, html, safe_html=False):
    """Clean the HTML."""
    soup = await hass.async_add_executor_job(BeautifulSoup, html, "html.parser")
    if body := soup.find("body"):
        if safe_html:
            blacklist = ["script", "style"]
            for tag in soup.find_all():
                if tag.name.lower() in blacklist:
                    # blacklisted tags are removed in their entirety
                    tag.extract()
            return str(body)

        # get text
        text = body.get_text()

        # break into lines and remove leading and trailing space on each
        lines = (line.strip() for line in text.splitlines())
        # break multi-headlines into a line each
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        # drop blank lines
        text = "\n".join(chunk for chunk in chunks if chunk)
        return text.replace("\xa0", " ")

    return html


async def async_parse_email(
    hass: HomeAssistant, mail, html_body, show_body, cached=None
):
    """Get the email attributes that require the HTML body to be parsed.

    Parsing the body with BeautifulSoup is expensive and this is called from
    the event loop on every coordinator refresh, so the previous result for
    the email is reused for as long as its body is unchanged. Without a body
    (it is only requested when it is shown) there is nothing to parse and
    nothing is reused.

    Returns a tuple of (last_modified,  body to show or None, has_attachments).
    """

    last_modified = mail.modified
    if last_modified and cached is not None and cached[0] == last_modified:
        return {mail.object_id: cached}

    if show_body or html_body:
        body = await async_clean_html(hass, mail.body, safe_html=html_body)
    else:
        body = None

    has_attachments = await hass.async_add_executor_job(
        getattr, mail, "has_attachments"
    )
    return {mail.object_id: (last_modified, body, has_attachments)}


def get_email_attributes(mail, download_attachments, parsed):
    """Get the email attributes."""
    _, body, has_attachments = parsed
    data = {
        "subject": mail.subject,
        "received": mail.received.strftime(DATETIME_FORMAT),
        "to": [x.address for x in mail.to],
        "cc": [x.address for x in mail.cc],
        "sender": mail.sender.address,
        "has_attachments": has_attachments,
        "importance": mail.importance.value,
        "is_read": mail.is_read,
        "flag": {
            "is_flagged": mail.flag.is_flagged,
            "is_completed": mail.flag.is_completed,
            "due_date": mail.flag.due_date,
            "completion_date": mail.flag.completition_date,
        },
    }

    if body is not None:
        data["body"] = body
    if download_attachments:
        data["attachments"] = [x.name for x in mail.attachments]

    return data


def build_message(hass: HomeAssistant, data, message, new_message_attachments):
    """Build a message to send."""
    is_html = False
    photos = []
    if data:
        is_html = data.get(ATTR_MESSAGE_IS_HTML, False)
        photos = data.get(ATTR_PHOTOS, [])
    if is_html or photos:
        message = f"""
            <html>
                <body>
                    {message}"""
        message += _build_photo_content(hass, photos, new_message_attachments)
        message += "</body></html>"

    return message


def _build_photo_content(hass: HomeAssistant, photos, new_message_attachments):
    photos_content = ""
    for i, photo in enumerate(photos, start=1):
        if photo.startswith("http"):
            photos_content += f'<br><img src="{photo}">'
        else:
            photo = _get_ha_filepath(hass, photo)
            new_message_attachments.add(photo)
            att = new_message_attachments[-1]
            att.is_inline = True
            att.content_id = str(i)
            photos_content += f'<br><img src="cid:{att.content_id}">'

    return photos_content


def build_attachments(hass: HomeAssistant, data, new_message_attachments):
    """Build the attachments."""
    attachments = []
    zip_attachments = False
    zip_name = None
    cleanup_files = []
    if data:
        attachments = data.get(ATTR_ATTACHMENTS, [])
        zip_attachments = data.get(ATTR_ZIP_ATTACHMENTS, False)
        zip_name = data.get(ATTR_ZIP_NAME, None)

    attachments = [_get_ha_filepath(hass, x) for x in attachments]
    if attachments and zip_attachments:
        z_file = _zip_files(attachments, zip_name)
        new_message_attachments.add(z_file)
        cleanup_files.append(z_file)

    else:
        for attachment in attachments:
            new_message_attachments.add(attachment)
    return cleanup_files


def cleanup(cleanup_files):
    """Cleanup any files."""
    for filename in cleanup_files:
        os.remove(filename)


def _get_ha_filepath(hass: HomeAssistant, filepath):
    """Get the file path."""
    _filepath = Path(filepath)
    if _filepath.parts[0] == "/" and _filepath.parts[1] == "config":
        _filepath = os.path.join(hass.config.config_dir, *_filepath.parts[2:])

    if not os.path.isfile(_filepath):
        if not os.path.isfile(filepath):
            raise ValueError(f"Could not access file {filepath} at {_filepath}")
        return filepath  # pragma: no cover
    return _filepath


def _zip_files(filespaths, zip_name):
    """Zip the files."""
    if not zip_name:
        zip_name = "archive.zip"
    if Path(zip_name).suffix != ".zip":
        zip_name += ".zip"

    with zipfile.ZipFile(zip_name, mode="w") as zip_file:
        for file_path in filespaths:
            zip_file.write(file_path, os.path.basename(file_path))
    return zip_name
