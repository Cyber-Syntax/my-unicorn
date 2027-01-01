"""Centralized constants module for my-unicorn application.

This module serves as the single source of truth for all shared constants
across the my-unicorn codebase. Constants are organized by logical categories
and use typing.Final annotations to ensure immutability.

Usage:
    from my_unicorn.constants import GLOBAL_CONFIG_VERSION, APP_CONFIG_VERSION
"""

from pathlib import Path
from typing import Final, Literal

# =============================================================================
# Configuration Constants
# =============================================================================

# Global settings config version (settings.conf)
# This is separate from app state and catalog config versions
GLOBAL_CONFIG_VERSION: Final[str] = "1.1.0"

# App state config version (apps/*.json)
# If actual version in file doesn't match, migration is needed
APP_CONFIG_VERSION: Final[str] = "2.0.0"

# Catalog config version (catalog/*.json)
# If actual version in file doesn't match, migration is needed
CATALOG_CONFIG_VERSION: Final[str] = "2.0.0"

# Configuration directory and file names
CONFIG_FILE_NAME: Final[str] = "settings.conf"

# Default config directory name under the user's home directory
DEFAULT_CONFIG_SUBDIR: Final[str] = ".config"

# Application-specific subdirectory under the config directory
CONFIG_DIR_NAME: Final[str] = "my-unicorn"

# Lock file path for single-instance locking (uses /tmp for transient storage)
LOCKFILE_PATH: Final[Path] = Path("/tmp/my-unicorn.lock")  # noqa: S108

# Default apps dir name under config
DEFAULT_APPS_DIR_NAME: Final[str] = "apps"

# Configuration defaults
DEFAULT_LOG_LEVEL: Final[str] = "INFO"

# Defaults used by the global config manager
DEFAULT_MAX_CONCURRENT_DOWNLOADS: Final[int] = 5
DEFAULT_MAX_BACKUP: Final[int] = 1
DEFAULT_CONSOLE_LOG_LEVEL: Final[str] = "INFO"

# Date/time formats used in config headers and saved timestamps
ISO_DATETIME_FORMAT: Final[str] = "%Y-%m-%d %H:%M:%S"

# Config section and key names
SECTION_DEFAULT: Final[str] = "DEFAULT"
SECTION_NETWORK: Final[str] = "network"
SECTION_DIRECTORY: Final[str] = "directory"

KEY_CONFIG_VERSION: Final[str] = "config_version"
KEY_MAX_CONCURRENT_DOWNLOADS: Final[str] = "max_concurrent_downloads"
KEY_MAX_BACKUP: Final[str] = "max_backup"
KEY_LOG_LEVEL: Final[str] = "log_level"
KEY_CONSOLE_LOG_LEVEL: Final[str] = "console_log_level"

# Known directory keys expected in the directory section
DIRECTORY_KEYS: Final[tuple[str, ...]] = (
    "download",
    "storage",
    "backup",
    "icon",
    "settings",
    "logs",
    "cache",
)

# =============================================================================
# Configuration migration constants
# =============================================================================

# Timestamp format used when creating backup filenames for configs
CONFIG_BACKUP_TIMESTAMP_FORMAT: Final[str] = "%Y%m%d_%H%M%S"

# Backup filename extension and glob pattern pieces
CONFIG_BACKUP_EXTENSION: Final[str] = ".backup"

# Template for backup suffix (used with timestamp)
CONFIG_BACKUP_SUFFIX_TEMPLATE: Final[str] = ".{timestamp}.backup"

# Fallback versions used by migration checks
CONFIG_FALLBACK_OLD_VERSION: Final[str] = "0.0.0"
CONFIG_FALLBACK_PREVIOUS_VERSION: Final[str] = "1.0.0"

# Config migration print prefix for console fallback messages
CONFIG_MIGRATION_PRINT_PREFIX: Final[str] = "Config Migration"

# Network and directory key names used in migration/validation
KEY_RETRY_ATTEMPTS: Final[str] = "retry_attempts"
KEY_TIMEOUT_SECONDS: Final[str] = "timeout_seconds"

KEY_STORAGE: Final[str] = "storage"

# =============================================================================
# Logging Constants
# =============================================================================

# Rotation threshold - rotate when log exceeds this size (bytes)
LOG_ROTATION_THRESHOLD_BYTES: Final[int] = 10 * 1024 * 1024  # 10 MB

# Number of backup files to keep for rotated logs
LOG_BACKUP_COUNT: Final[int] = 5

# Timestamp format for rotated log filenames
LOG_ROTATION_TIMESTAMP_FORMAT: Final[str] = "%Y%m%d_%H%M%S"

# Console and file format strings used by the logger
LOG_CONSOLE_FORMAT: Final[str] = (
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
LOG_CONSOLE_DATE_FORMAT: Final[str] = "%H:%M:%S"
LOG_FILE_FORMAT: Final[str] = (
    "%(asctime)s - %(name)s - %(levelname)s - "
    "%(funcName)s:%(lineno)d - %(message)s"
)
LOG_FILE_DATE_FORMAT: Final[str] = "%Y-%m-%d %H:%M:%S"

# Color mapping for console output levels
LOG_COLORS: Final[dict[str, str]] = {
    "DEBUG": "\033[36m",  # Cyan
    "INFO": "\033[32m",  # Green
    "WARNING": "\033[33m",  # Yellow
    "ERROR": "\033[31m",  # Red
    "CRITICAL": "\033[35m",  # Magenta
    "RESET": "\033[0m",
}

# =============================================================================
# Desktop (.desktop) file related constants
# =============================================================================

# User-specific applications subpath under the home directory, expressed as
# path parts so callers can join with Path.home(). Example: (~, .local, share,
# applications)
DESKTOP_USER_APPLICATIONS_SUBPATH: Final[tuple[str, ...]] = (
    ".local",
    "share",
    "applications",
)

# System application directories to check (in order of preference)
DESKTOP_SYSTEM_APPLICATION_DIRS: Final[tuple[str, ...]] = (
    "/usr/local/share/applications",
    "/usr/share/applications",
)

# Desktop file section header and version
DESKTOP_SECTION_HEADER: Final[str] = "[Desktop Entry]"
DESKTOP_FILE_VERSION: Final[str] = "1.0"
DESKTOP_FILE_TYPE: Final[str] = "Application"

# Exec parameter to append for browsers to accept a URL
DESKTOP_BROWSER_EXEC_PARAM: Final[str] = "%u"

# Default categories used for desktop entries
DESKTOP_BROWSER_CATEGORIES: Final[tuple[str, ...]] = ("Network", "WebBrowser")
DESKTOP_DEFAULT_CATEGORIES: Final[tuple[str, ...]] = ("Utility",)

# Default keywords for browsers
DESKTOP_BROWSER_KEYWORDS: Final[tuple[str, ...]] = (
    "web",
    "browser",
    "internet",
)

# Common browser MIME types
DESKTOP_BROWSER_MIME_TYPES: Final[tuple[str, ...]] = (
    "text/html",
    "text/xml",
    "application/xhtml+xml",
    "application/xml",
    "application/rss+xml",
    "application/rdf+xml",
    "image/gif",
    "image/jpeg",
    "image/png",
    "x-scheme-handler/http",
    "x-scheme-handler/https",
    "x-scheme-handler/ftp",
    "x-scheme-handler/chrome",
    "video/webm",
    "application/x-xpinstall",
)

# Known browser executable names to help auto-detection
DESKTOP_BROWSER_NAMES: Final[tuple[str, ...]] = (
    "helium-linux",
    "zen-browser",
    "firefox",
    "chrome",
    "chromium",
    "brave",
    "vivaldi",
    "opera",
    "edge",
    "safari",
    "tor-browser",
    "librewolf",
    "waterfox",
)

# Icon file extensions to probe when resolving icons
DESKTOP_ICON_EXTENSIONS: Final[tuple[str, ...]] = (
    ".png",
    ".svg",
    ".ico",
    ".xpm",
)

# =============================================================================
# Icon acquisition related constants
# =============================================================================

# Default icon extension used when none can be inferred from a URL
DEFAULT_ICON_EXTENSION: Final[str] = "png"

# Supported icon file extensions (used when extracting/extensions detection)
SUPPORTED_EXTENSIONS: Final[frozenset[str]] = frozenset(
    {".svg", ".png", ".ico"}
)

# Icon source identifiers used by the icon acquisition service
ICON_SOURCE_EXTRACTION: Final[str] = "extraction"
ICON_SOURCE_GITHUB: Final[str] = "github"
ICON_SOURCE_NONE: Final[str] = "none"

# =============================================================================
# Backup service constants
# =============================================================================

# Filename for backup metadata stored per-app
BACKUP_METADATA_FILENAME: Final[str] = "metadata.json"

# Suffix used for corrupted metadata backups
BACKUP_METADATA_CORRUPTED_SUFFIX: Final[str] = ".json.corrupted"

# Temporary file naming for atomic metadata writes
BACKUP_METADATA_TMP_PREFIX: Final[str] = ".metadata_"
BACKUP_METADATA_TMP_SUFFIX: Final[str] = ".json.tmp"

# Temporary file suffix used when creating temp backup copies
BACKUP_TEMP_SUFFIX: Final[str] = ".tmp"

# AppImage filename suffix (case sensitive)
APPIMAGE_SUFFIX: Final[str] = ".AppImage"

# =============================================================================
# Hashing / verification constants
# =============================================================================

# Supported hash algorithms across verification code
SUPPORTED_HASH_ALGORITHMS: Final[tuple[str, ...]] = (
    "sha256",
    "sha512",
)

# Type alias for supported hash types used across verification modules
HashType = Literal["sha256", "sha512"]

# Default hash algorithm when none is specified/detected
DEFAULT_HASH_TYPE: Final[HashType] = "sha256"

# Default hash to prefer for YAML checksum files
YAML_DEFAULT_HASH: Final[HashType] = "sha512"

# Preferred order when checking multiple hash types
HASH_PREFERENCE_ORDER: Final[tuple[HashType, ...]] = (
    "sha512",
    "sha256",
)

# Per-file checksum suffixes — directly appended to the asset filename,
# e.g. "MyApp.AppImage.sha256". Derived from SUPPORTED_HASH_ALGORITHMS so
# adding a new algorithm here automatically propagates everywhere.
CHECKSUM_FILE_SUFFIXES: Final[tuple[str, ...]] = (
    ".sha256",
    ".sha512",
    ".sha256sum",
    ".sha512sum",
)

# Extensions that identify a YAML-format checksum file (electron-builder).
YAML_CHECKSUM_EXTENSIONS: Final[tuple[str, ...]] = (".yml", ".yaml")

# Extensions that identify a DIGEST-format checksum file.
DIGEST_FILE_SUFFIXES: Final[tuple[str, ...]] = (".digest", ".DIGEST")

# =============================================================================
# Installation and Update Constants
# =============================================================================


# Installation source identifiers
class InstallSource:
    """Constants for installation sources."""

    CATALOG: Final[str] = "catalog"
    URL: Final[str] = "url"


# Verification method identifiers
class VerificationMethod:
    """Constants for verification methods."""

    DIGEST: Final[str] = "digest"
    SIGNATURE: Final[str] = "signature"
    NONE: Final[str] = "none"


# Version placeholder for unknown/missing versions
VERSION_UNKNOWN: Final[str] = "unknown"

# =============================================================================
# Common Error Message Patterns
# =============================================================================

# Error message templates for consistency
ERROR_NO_APPIMAGE_ASSET: Final[str] = "No suitable AppImage asset found"
ERROR_NO_RELEASE_FOUND: Final[str] = "No release found for {owner}/{repo}"
ERROR_INVALID_GITHUB_CONFIG: Final[str] = (
    "Invalid GitHub configuration in catalog: {error}"
)
ERROR_INVALID_GITHUB_URL: Final[str] = "Invalid GitHub URL: {error}"
ERROR_GITHUB_UNAUTHORIZED: Final[str] = (
    "GitHub token is invalid or revoked (401). "
    "Run 'my-unicorn token --save' to update it."
)
ERROR_VERIFICATION_FAILED: Final[str] = "Verification failed: {error}"
ERROR_CONFIGURATION_MISSING: Final[str] = (
    "No configuration found for app: {app_name}"
)
ERROR_CATALOG_MISSING: Final[str] = (
    "App '{app_name}' references catalog '{catalog_ref}',\n"
    "but catalog entry is missing or invalid. Please reinstall."
)
ERROR_UNKNOWN_APPS_OR_URLS: Final[str] = (
    "Unknown applications or invalid URLs: {targets}.\n"
    "Use 'my-unicorn catalog --available' to see available apps."
)
ERROR_DESKTOP_ENTRY_FAILED: Final[str] = "Desktop entry creation failed"
ERROR_CONFIGURATION_GENERIC: Final[str] = "Configuration error"
ERROR_UNEXPECTED: Final[str] = "Unexpected error: {error}"

# =============================================================================
# Github API and related constants
# ============================================================================

# DEFAULT CONCURRENT DOWNLOAD LIMITS
#
# NOTE:
#
# GitHub enforces a secondary rate limit that allows a maximum of 100 concurrent requests.
# This limit is shared across both the REST API and the GraphQL API.
#
# According to GitHub developers, this limit is not configurable and is subject to change
# so we set a conservative default of 1-20 concurrent downloads for now
# we may need to decrease or increase this limit based on GitHub's rate limit changes.
# https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api
MIN_CONCURRENT_DOWNLOADS = 1
MAX_CONCURRENT_DOWNLOADS = 20


# API NETWORK RELATED
HTTP_UNAUTHORIZED = 401
HTTP_NOT_FOUND = 404

# API ASSET FILTERING
#
# These keywords are used to filter out unstable
# or incompatible assets from the API response.
UNSTABLE_VERSION_KEYWORDS = (
    "experimental",
    "beta",
    "alpha",
    "rc",
    "pre",
    "dev",
    "test",
    "nightly",
)

INCOMPATIBLE_PLATFORM_PATTERNS = [
    # Windows patterns
    r"(?i)win(32|64)",
    r"(?i)windows",
    r"(?i)legacy.*win",
    r"(?i)portable.*win",
    # macOS patterns
    r"(?i)mac(?!ro)",
    r"(?i)darwin",
    r"(?i)osx",
    r"(?i)(?:^|[-_.])apple(?:[-_.]|$)",
    # ARM-specific YAML files
    r"(?i)latest.*arm.*\.ya?ml$",
    r"(?i)arm.*latest.*\.ya?ml$",
    # macOS-specific YAML files
    r"(?i)latest.*mac.*\.ya?ml$",
    r"(?i)mac.*latest.*\.ya?ml$",
    # ARM architecture patterns
    r"(?i)arm64",
    r"(?i)aarch64",
    r"(?i)armv7l?",
    r"(?i)armhf",
    r"(?i)armv6",
    # Source archive patterns
    r"(?i)[-_.]src[-_.]",
    r"(?i)[-_.]source[-_.]",
    # Experimental builds
    r"(?i)experimental",
    r"(?i)qt6.*experimental",
]

INCOMPATIBLE_PLATFORM_EXTENSIONS = (
    ".msi",
    ".exe",
    ".dmg",
    ".pkg",
)
