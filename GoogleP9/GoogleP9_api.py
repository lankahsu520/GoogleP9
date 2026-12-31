# -*- coding: utf-8 -*-
"""
 ***************************************************************************
 * Copyright (C) 2026, Lanka Hsu, <lankahsu@gmail.com>, et al.
 *
 * This software is licensed as described in the file COPYING, which
 * you should have received as part of this distribution.
 *
 * You may opt to use, copy, modify, merge, publish, distribute and/or sell
 * copies of the Software, and permit persons to whom the Software is
 * furnished to do so, under the terms of the COPYING file.
 *
 * This software is distributed on an "AS IS" basis, WITHOUT WARRANTY OF ANY
 * KIND, either express or implied.
 *
 ***************************************************************************
"""

import pickle
import os
from google_auth_oauthlib.flow import Flow, InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google.auth.transport.requests import Request

from utilsP9.utilsP9_api import *

class GoogleP9_ctx(utilsP9_ctx):

	# 登入
	def GoogleP9_login(self):
		DBG_TR_LN(DBG_TXT_ENTER)

		if os.path.exists(self.pickle_f_credentials):
			with open(self.pickle_f_credentials, 'rb') as credentials:
				self.credentials = pickle.load(credentials)

		if not self.credentials or not self.credentials.valid:
			if self.credentials and self.credentials.expired and self.credentials.refresh_token:
				self.credentials.refresh(Request())
			else:
				self.flow = InstalledAppFlow.from_client_secrets_file(self.json_f_OAuth, self.scopes)
				self.credentials = self.flow.run_local_server(port=0)

			with open(self.pickle_f_credentials, 'wb') as credentials:
				pickle.dump(self.credentials, credentials)

		self.token = self.credentials.token
		DBG_IF_LN(f"(token: {self.token})")
		self.__is_login = True

	def release(self):
		if ( self.is_quit == 0 ):
			self.is_quit = 1
			DBG_DB_LN(DBG_TXT_DONE)

	def ctx_init(self):
		DBG_DB_LN(DBG_TXT_ENTER)

		self.__is_login = False

		self.json_f_OAuth = None
		self.pickle_f_credentials = None
		self.scopes = None

		self.flow = None
		self.credentials = None
		self.token = None

	def __init__(self, **kwargs):
		if ( isPYTHON(PYTHON_V3) ):
			super().__init__(**kwargs)
		else:
			super(GoogleP9_ctx, self).__init__(**kwargs)

		DBG_TR_LN(DBG_TXT_ENTER)
		self._kwargs = kwargs
		self.ctx_init()

	def parse_args(self, args):
		DBG_TR_LN(DBG_TXT_ENTER)
		self._args = args
		self.json_f_OAuth = args["json_f_OAuth"]
		self.scopes = args["scopes"]
		self.pickle_f_credentials = args["pickle_f_credentials"]

	def start(self, args={}):
		DBG_TR_LN(DBG_TXT_START)
		self.parse_args(args)

		DBG_IF_LN(f"(json_f_OAuth: {self.json_f_OAuth})")
		DBG_IF_LN(f"(scopes: {self.scopes})")

		self.GoogleP9_login()

#GoogleP9_mgr = GoogleP9_ctx()
#GoogleP9_mgr.release()