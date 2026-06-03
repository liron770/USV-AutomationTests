"""
API tests aligned with GeoAlgtrOpenAPI v1.4.4 (ATR-GEO-PC API).

Run against a live server:
  GEOALGTR_API_BASE=http://localhost:8000 pytest -v

Many endpoints return 4xx/5xx when pipelines, files, or Docker are absent;
those responses are still valid per the OpenAPI document.
"""

from __future__ import annotations
import io
from typing import Iterable
from utils import *
from data import *
import pytest
import requests


class TestGetEndpoints:
    def test_get_root(self) -> None:
        assertion_Get("")

    def test_get_api_info(self) -> None:
       assertion_Get("/api-info")

    def test_get_api_docs(self) -> None:
        assertion_Get("/api-docs")

    def test_get_arpa_msg(self) -> None:
        assertion_Get("/get_arpa_msg")

    def test_status(self) -> None:
        assertion_Get("/status")

    def test_check_port_release(self) -> None:
        assertion_Get("/check_port_release")

    def test_configuration(self) -> None:
        assertion_Get("/configuration")

class TestPostJsonEndpoints:
    def test_start(self) -> None:
        assertion_Post("/start")
    def test_stop(self) -> None:
        assertion_Post("/stop")
    def test_start_rtsp(self) -> None:
         assertion_Post("/start_rtsp")
    def test_stop_rtsp(self) -> None:
        assertion_Post("/stop_rtsp")
    def test_bitrate(self) -> None:
        assertion_Post("/bitrate?bitrate=3000000")
    def test_imu(self) -> None:
        assertion_Post("imu?pitch=1&roll=2")
    def test_XML(self) -> None:
        assertion_Post("/cot/xml?xml={XML}")
    def test_stop_server_day_mode(self) -> None:
        assertion_Post("/stop_server_day_mode")


    


    




