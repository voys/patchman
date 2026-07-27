# Copyright 2012 VPAC, http://www.vpac.org
# Copyright 2013-2021 Marcus Furlong <furlongm@gmail.com>
#
# This file is part of Patchman.
#
# Patchman is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, version 3 only.
#
# Patchman is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with Patchman. If not, see <http://www.gnu.org/licenses/>

from django.template import Library
from django.templatetags.static import static
from django.utils.html import format_html

register = Library()


@register.simple_tag
def yes_no_button_repo_en(repo):

    repo_url = repo.get_absolute_url()
    icon = static('img/icon-yes.gif') if repo.enabled else static('img/icon-no.gif')
    alt = 'Enabled' if repo.enabled else 'Disabled'
    return format_html(
        '<button onclick="repo_toggle_enabled(\'{}\', this, event)"><img src="{}" alt="{}" /></button>',
        repo_url, icon, alt,
    )


@register.simple_tag
def yes_no_button_repo_sec(repo):

    repo_url = repo.get_absolute_url()
    icon = static('img/icon-yes.gif') if repo.security else static('img/icon-no.gif')
    alt = 'Security' if repo.security else 'Non-Security'
    return format_html(
        '<button onclick="repo_toggle_security(\'{}\', this, event)"><img src="{}" alt="{}" /></button>',
        repo_url, icon, alt,
    )
