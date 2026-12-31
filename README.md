# GoogleP9

# 1. Overview

>  GoogleP9 is an api of [Google Photos APIs](https://developers.google.com/photos?hl=zh-tw).  為什麼要再次包裝 api，只有真正的開發者才能體會官網提供的困難度。

# 2. Depend on

## - [utilsP9](https://github.com/lankahsu520/utilsP9)
## - [Google Photos APIs](https://developers.google.com/photos?hl=zh-tw)

> 在網路上都是文字介紹，很多都是再把官方的文件重複一遍，能用的文件幾乎沒有，只能慢慢摸索。

#### A. 新增專案

> 前往 [Google API 控制台](https://console.developers.google.com/apis/library?hl=zh-tw)。點選新增專案

![Google001](./images/Google001.png)

> 輸入專案名稱

![Google002](./images/Google002.png)

#### B.  設定 Google 驗證平台

> 搜尋 "Google 驗證平台"

![Google003](./images/Google003.png)

> 進行專案設定，只要照著步驟輸入
>
> 應用程式名稱：GP9
>
> 使用者支援電子郵件：lankahsu@gmail.com
>
> 目標對象：外部
>
> 聯絡資訊：lankahsu@gmail.com

![Google004](./images/Google004.png)

#### C. 啟用 API

> 搜尋 "Google Photos Library API" 和 "Google Picker API"，然後啟用。

![Google005](./images/Google005.png)

> 點選 Google Photos Library API

![Google006](./images/Google006.png)

> 點選`啟用`

![Google007](./images/Google007.png)

#### D. 設定 OAuth

> 點選`憑證`，建立 `OAuth 用戶端 ID`

![Google008](./images/Google008.png)

> 選擇`應用程式類型`和輸入`名稱`
>
> 應用程式類型：電腦版應用程式
>
> 名稱：GoogleP9

![Google009](./images/Google009.png)

> 記得下載 JSON
>

![Google010](./images/Google010.png)

> 如果忘了下載 JSON，進入編輯

![Google011](./images/Google011.png)

> 點選`資訊與摘要`

![Google012](./images/Google012.png)

> 看到提示，只能照著做
>
> *您無法再查看及下載用戶端密鑰。如果下方的密鑰已遺失，請新增密鑰。務必妥善留存用戶端密鑰，並特別小心保護，不要將密鑰提交至程式碼存放區。*

![Google013](./images/Google013.png)

#### E. 新增測試使用者

> 搜尋 "Google Auth Platform"

![Google014](./images/Google014.png)

> 輸入自己的 Gmail 地址
>
> Gmail: lankahsu@gmail.com

![Google015](./images/Google015.png)

#### F. [安裝 Google 用戶端程式庫](https://developers.google.com/workspace/sheets/api/quickstart/python?hl=zh-tw#install_the_google_client_library)

```bash
$ pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

#### G. 測試

> 取得 toke file - credentials.pickle

```bash
# 將 OAuth client ID 放入
$ mkdir -p /work/certs/GoogleP9
$ cp client_secret_xxx.json /work/certs/GoogleP9/client_secret.json
$ ll /work/certs/GoogleP9/
# 刪除舊的 token
$ rm /work/certs/GoogleP9/credentials.pickle

# 簡單的測試
$ make GoogleLogin_123

==> python 3.12 - run: GoogleLogin_123
#PYTHONPATH=/work/codebase/lankahsu520/GoogleP9/python python -m GoogleP9.GoogleLogin_123 -d 3
./GoogleLogin_123.py -d 3
[29616/29616] utilsP9_api.py|argsX_dump:0057 - {'json_f_OAuth': '/work/certs/GoogleP9/client_secret.json', 'pickle_f_credentials': '/work/certs/GoogleP9/credentials.pickle', 'scopes': ['https://www.googleapis.com/auth/photospicker.mediaitems.readonly'], 'verbose': True}
[29616/29616] GoogleP9_api.py|start:0091 - (json_f_OAuth: /work/certs/GoogleP9/client_secret.json)
[29616/29616] GoogleP9_api.py|start:0092 - (scopes: ['https://www.googleapis.com/auth/photospicker.mediaitems.readonly'])
Please visit this URL to authorize this application: https://accounts.google.com/o/oauth2/auth?response_type=code&client_id=300155621121-qgi93ksgjcqdg198c62kkho9vg52o3cv.apps.googleusercontent.com&redirect_uri=http%3A%2F%2Flocalhost%3A33457%2F&scope=https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fphotospicker.mediaitems.readonly&state=46QqcJ0QluEDwC0tWa8vp05NI71HeG&code_challenge=hADQDSNVuP9WvLfAuCmH-eZgmWvQAYneiK03HibqdgY&code_challenge_method=S256&access_type=offline


[305123/305123] GoogleLogin_123.py|main:0130 - Bye-Bye !!! (app_quit_get: 1)

$ tree -L 1 /work/certs/GoogleP9/
/work/certs/GoogleP9/
├── client_secret.json
└── credentials.pickle

0 directories, 2 files
```

> 執行過程中會自動開啟瀏覽器，如果沒有請自行輸入LOG中的網址。
>
> 然後選擇剛測試使用者

![Google016](./images/Google016.png)

![Google017](./images/Google017.png)

> 授與存取權

![Google018](./images/Google018.png)

# 3. Current Status

## 3.1. [Google Photos APIs](https://developers.google.com/photos?hl=zh-tw)

> 提供兩種強大的 API - [Google Photos Picker API](https://developers.google.com/photos/picker/guides/get-started-picker) 和 [Google Photos Library API](https://developers.google.com/photos/library/guides/get-started-library)

# 4. Build

```bash
Do nothing
```
# 5. Example or Usage

## - GoogleLogin_123.py : Google OAuth Login example


# 6. Documentation
> Run an example and read it.

# Appendix

# I. Study

## I.1. Official - [Google Photos APIs](https://developers.google.com/photos?hl=zh-tw)

> 提供兩種強大的 API

### I.1.1. [Google Photos Picker API](https://developers.google.com/photos/picker/guides/get-started-picker)

- [Picker API 指南](https://developers.google.com/photos/picker/guides/get-started-picker?hl=zh-tw)
- [Picker API 參考文件](https://developers.google.com/photos/picker/reference/rest?hl=zh-tw)
- [Picker API 範例](https://developers.google.com/photos/picker/samples?hl=zh-tw)

### I.1.2. [Google Photos Library API](https://developers.google.com/photos/library/guides/get-started-library)

- [Library API 指南](https://developers.google.com/photos/library/guides/get-started-library?hl=zh-tw)
- [Library API 參考說明文件](https://developers.google.com/photos/library/reference/rest?hl=zh-tw)
- [Library API 範例](https://developers.google.com/photos/library/samples?hl=zh-tw)

## I.2. Youtube - [Google Photos API and Python | Getting Started (Part 1)](https://www.youtube.com/watch?v=dkxcd2Q3Qwo)

# II. Debug

# III. Glossary

# IV. Tool Usage

# Author

> Created and designed by [Lanka Hsu](lankahsu@gmail.com).

# License

> [awsP9](https://github.com/lankahsu520/awsP9) is under the New BSD License (BSD-3-Clause).