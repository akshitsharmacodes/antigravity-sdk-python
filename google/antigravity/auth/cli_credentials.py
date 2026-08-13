# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Helper module to access Antigravity CLI credentials."""

import logging
try:
  import keyring
except ImportError:
  keyring = None

_KEYRING_SERVICE = "gemini"
_KEYRING_ACCOUNT = "antigravity"

def get_cli_oauth_token() -> str | None:
  """Retrieves the OAuth token saved by the `agy` CLI, if available.
  
  Returns:
    The OAuth token string, or None if not found or keyring is unavailable.
  """
  if keyring is None:
    logging.debug("keyring is not installed. Cannot retrieve CLI credentials.")
    return None
    
  try:
    token = keyring.get_password(_KEYRING_SERVICE, _KEYRING_ACCOUNT)
    return token
  except Exception as e:
    logging.debug("Failed to retrieve CLI credentials from keyring: %s", e)
    return None
