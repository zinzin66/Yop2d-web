#!/usr/bin/env python3
"""Ancien nom : la partie YopNext du site (accueil de YopNext + tous ses guides) est maintenant fabriquée par outils/generer_yopd.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generer_yopd

if __name__ == '__main__':
    generer_yopd.main()
