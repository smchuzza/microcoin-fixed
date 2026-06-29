#!/usr/bin/env python3
"""
MicroCoin node entry point.

Runs the full MicroCore node implementation from node_full.py.
Usage:
  python3 node.py --genesis --username mynode
  python3 node.py --username mynode --peer 127.0.0.1:8081
"""

from node_full import main
import asyncio
import sys

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[SHUTDOWN] Node stopped by user")
        sys.exit(0)
