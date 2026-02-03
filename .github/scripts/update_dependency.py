#!/usr/bin/env python3
"""
Dependency Update Script for Version Upgrade Agent

This script updates dependencies in various package manager files:
- pyproject.toml (Python)
- requirements.txt (Python)
- package.json (Node.js)
- Cargo.toml (Rust)
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Optional


def update_pyproject_toml(package: str, version: str) -> bool:
    """Update dependency version in pyproject.toml"""
    pyproject_path = Path("pyproject.toml")

    if not pyproject_path.exists():
        return False

    content = pyproject_path.read_text()
    original_content = content

    # Pattern to match the package in dependencies array
    # Handles: "package>=1.0.0", "package[extra]>=1.0.0", etc.
    patterns = [
        # Match with extras: package[extra]>=version
        (rf'("{re.escape(package)}\[[\w,]+\])([><=!]+)([\d.]+[^\s,"]*)',
         rf'\g<1>{version_operator(version)}{version}'),
        # Match without extras: package>=version
        (rf'("{re.escape(package)}")([><=!]+)([\d.]+[^\s,"]*)',
         rf'\g<1>{version_operator(version)}{version}'),
    ]

    for pattern, replacement in patterns:
        if re.search(pattern, content):
            content = re.sub(pattern, replacement, content)
            break

    if content != original_content:
        pyproject_path.write_text(content)
        print(f"✅ Updated {package} in pyproject.toml")
        return True

    # If no match found, try to add it
    print(f"⚠️  Package {package} not found in pyproject.toml")
    return False


def update_requirements_txt(package: str, version: str) -> bool:
    """Update dependency version in requirements.txt"""
    req_path = Path("requirements.txt")

    if not req_path.exists():
        return False

    lines = req_path.read_text().splitlines()
    updated = False

    for i, line in enumerate(lines):
        # Skip comments and empty lines
        if line.strip().startswith('#') or not line.strip():
            continue

        # Match package name (with or without extras)
        if line.strip().split('[')[0].split('=')[0].split('>')[0].split('<')[0].strip() == package:
            # Keep extras if present
            match = re.match(rf'^({re.escape(package)}(?:\[[\w,]+\])?)', line)
            if match:
                package_with_extras = match.group(1)
                lines[i] = f"{package_with_extras}{version_operator(version)}{version}"
                updated = True
                break

    if updated:
        req_path.write_text('\n'.join(lines) + '\n')
        print(f"✅ Updated {package} in requirements.txt")
        return True

    print(f"⚠️  Package {package} not found in requirements.txt")
    return False


def update_package_json(package: str, version: str) -> bool:
    """Update dependency version in package.json"""
    pkg_path = Path("package.json")

    if not pkg_path.exists():
        return False

    with open(pkg_path, 'r') as f:
        data = json.load(f)

    updated = False
    for dep_type in ['dependencies', 'devDependencies', 'peerDependencies']:
        if dep_type in data and package in data[dep_type]:
            # Preserve semver prefix (^, ~, etc.) if it doesn't have one
            old_version = data[dep_type][package]
            prefix = ''
            if old_version and old_version[0] in ['^', '~', '>', '<', '=']:
                prefix = old_version[0]
            elif version != 'latest' and not any(c in version for c in ['^', '~', '>', '<', '=']):
                prefix = '^'  # Default to caret for npm packages

            data[dep_type][package] = f"{prefix}{version}"
            updated = True
            print(f"✅ Updated {package} in package.json ({dep_type})")

    if updated:
        with open(pkg_path, 'w') as f:
            json.dump(data, f, indent=2)
            f.write('\n')
        return True

    print(f"⚠️  Package {package} not found in package.json")
    return False


def version_operator(version: str) -> str:
    """Determine appropriate version operator"""
    if version == 'latest':
        return '>='
    # If version already has an operator, return empty string
    if any(version.startswith(op) for op in ['>=', '<=', '==', '!=', '~=', '>', '<', '=']):
        return ''
    # Default to >= for Python packages
    return '>='


def fetch_latest_version(package: str) -> Optional[str]:
    """Fetch the latest version from PyPI (for Python packages)"""
    try:
        import urllib.request
        url = f"https://pypi.org/pypi/{package}/json"
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read())
            return data['info']['version']
    except Exception as e:
        print(f"⚠️  Could not fetch latest version for {package}: {e}")
        return None


def main():
    parser = argparse.ArgumentParser(
        description='Update dependency versions in package manager files'
    )
    parser.add_argument(
        '--package',
        required=True,
        help='Package name to update'
    )
    parser.add_argument(
        '--version',
        required=True,
        help='Target version (or "latest" to fetch from registry)'
    )

    args = parser.parse_args()

    package = args.package
    version = args.version

    # Fetch latest version if requested
    if version.lower() == 'latest':
        print(f"🔍 Fetching latest version for {package}...")
        latest = fetch_latest_version(package)
        if latest:
            version = latest
            print(f"📦 Latest version: {version}")
        else:
            print("❌ Could not determine latest version, using 'latest' as-is")

    print(f"\n🚀 Updating {package} to version {version}...\n")

    # Try updating in all supported file formats
    updated_any = False
    updated_any |= update_pyproject_toml(package, version)
    updated_any |= update_requirements_txt(package, version)
    updated_any |= update_package_json(package, version)

    if not updated_any:
        print(f"\n❌ Package {package} not found in any supported package files")
        sys.exit(1)

    print(f"\n✅ Successfully updated {package} to {version}")


if __name__ == '__main__':
    main()
