Last updated: 2026-12-06

# مكتبة pyrad للغة APL

مكتبة docs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `docs`.

## التثبيت

```
عمار مكتبة تحميل pyrad
```

أو من داخل مشروعك:

```apl
استورد docs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `docs`، فلازم تكون متسطبة:

```
pip install pyrad
```

## الكلمات اللي بتضيفها

**133 عنصراً عربياً** (الدوال: 129، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دوكس_باكيت_إنشاء_ID` | `pyrad.packet.CreateID` | دالة |
| `دوكس_باكيت_اكت_باكيت` | `pyrad.packet.AcctPacket` | دالة |
| `دوكس_باكيت_اكت_باكيت_إنشاء_ريبلي` | `pyrad.packet.AcctPacket.CreateReply` | دالة |
| `دوكس_باكيت_اكت_باكيت_ريكويست_باكيت` | `pyrad.packet.AcctPacket.RequestPacket` | دالة |
| `دوكس_باكيت_اكت_باكيت_فيريفي_اكت_ريكويست` | `pyrad.packet.AcctPacket.VerifyAcctRequest` | دالة |
| `دوكس_باكيت_اوث_باكيت` | `pyrad.packet.AuthPacket` | دالة |
| `دوكس_باكيت_اوث_باكيت_إنشاء_ريبلي` | `pyrad.packet.AuthPacket.CreateReply` | دالة |
| `دوكس_باكيت_اوث_باكيت_بو_ديكريبت` | `pyrad.packet.AuthPacket.PwDecrypt` | دالة |
| `دوكس_باكيت_اوث_باكيت_بو_كريبت` | `pyrad.packet.AuthPacket.PwCrypt` | دالة |
| `دوكس_باكيت_اوث_باكيت_ريكويست_باكيت` | `pyrad.packet.AuthPacket.RequestPacket` | دالة |
| `دوكس_باكيت_اوث_باكيت_فيريفي_اوث_ريكويست` | `pyrad.packet.AuthPacket.VerifyAuthRequest` | دالة |
| `دوكس_باكيت_اوث_باكيت_فيريفي_تشاب_باسود` | `pyrad.packet.AuthPacket.VerifyChapPasswd` | دالة |
| `دوكس_باكيت_باكيت` | `pyrad.packet.Packet` | دالة |
| `دوكس_باكيت_باكيت_أضف_اتريبوت` | `pyrad.packet.Packet.AddAttribute` | دالة |
| `دوكس_باكيت_باكيت_أضف_ميساج_اوثينتيكاتور` | `pyrad.packet.Packet.add_message_authenticator` | دالة |
| `دوكس_باكيت_باكيت_إنشاء_ID` | `pyrad.packet.Packet.CreateID` | دالة |
| `دوكس_باكيت_باكيت_إنشاء_اوثينتيكاتور` | `pyrad.packet.Packet.CreateAuthenticator` | دالة |
| `دوكس_باكيت_باكيت_إنشاء_ريبلي` | `pyrad.packet.Packet.CreateReply` | دالة |
| `دوكس_باكيت_باكيت_جلب` | `pyrad.packet.Packet.get` | دالة |
| `دوكس_باكيت_باكيت_جلب_ميساج_اوثينتيكاتور` | `pyrad.packet.Packet.get_message_authenticator` | دالة |
| `دوكس_باكيت_باكيت_خطأ` | `pyrad.packet.PacketError` | دالة |
| `دوكس_باكيت_باكيت_ديكود_باكيت` | `pyrad.packet.Packet.DecodePacket` | دالة |
| `دوكس_باكيت_باكيت_ريبلي_باكيت` | `pyrad.packet.Packet.ReplyPacket` | دالة |
| `دوكس_باكيت_باكيت_سالت_ديكريبت` | `pyrad.packet.Packet.SaltDecrypt` | دالة |
| `دوكس_باكيت_باكيت_سالت_كريبت` | `pyrad.packet.Packet.SaltCrypt` | دالة |
| `دوكس_باكيت_باكيت_فيريفي_ريبلي` | `pyrad.packet.Packet.VerifyReply` | دالة |
| `دوكس_باكيت_باكيت_فيريفي_ميساج_اوثينتيكاتور` | `pyrad.packet.Packet.verify_message_authenticator` | دالة |
| `دوكس_باكيت_باكيت_مفاتيح` | `pyrad.packet.Packet.keys` | دالة |
| `دوكس_باكيت_باكيت_يملك_مفتاح` | `pyrad.packet.Packet.has_key` | دالة |
| `دوكس_باكيت_كو_A_باكيت` | `pyrad.packet.CoAPacket` | دالة |
| `دوكس_باكيت_كو_A_باكيت_إنشاء_ريبلي` | `pyrad.packet.CoAPacket.CreateReply` | دالة |
| `دوكس_باكيت_كو_A_باكيت_ريكويست_باكيت` | `pyrad.packet.CoAPacket.RequestPacket` | دالة |
| `دوكس_باكيت_كو_A_باكيت_فيريفي_كو_A_ريكويست` | `pyrad.packet.CoAPacket.VerifyCoARequest` | دالة |
| `دوكس_بروكسي_بروكسي` | `pyrad.proxy.Proxy` | دالة |
| `دوكس_بيديكت_بي_قاموس` | `pyrad.bidict.BiDict` | دالة |
| `دوكس_بيديكت_بي_قاموس_أضف` | `pyrad.bidict.BiDict.Add` | دالة |
| `دوكس_بيديكت_بي_قاموس_جلب_باكوارد` | `pyrad.bidict.BiDict.GetBackward` | دالة |
| `دوكس_بيديكت_بي_قاموس_جلب_فوروارد` | `pyrad.bidict.BiDict.GetForward` | دالة |
| `دوكس_بيديكت_بي_قاموس_يملك_باكوارد` | `pyrad.bidict.BiDict.HasBackward` | دالة |
| `دوكس_بيديكت_بي_قاموس_يملك_فوروارد` | `pyrad.bidict.BiDict.HasForward` | دالة |
| `دوكس_تولس_ديكود_I_بف_6_ادريس` | `pyrad.tools.DecodeIPv6Address` | دالة |
| `دوكس_تولس_ديكود_I_بف_6_بريفيكس` | `pyrad.tools.DecodeIPv6Prefix` | دالة |
| `دوكس_تولس_ديكود_اتر` | `pyrad.tools.DecodeAttr` | دالة |
| `دوكس_تولس_ديكود_ادريس` | `pyrad.tools.DecodeAddress` | دالة |
| `دوكس_تولس_ديكود_اسيند_بيناري` | `pyrad.tools.DecodeAscendBinary` | دالة |
| `دوكس_تولس_ديكود_تاريخ` | `pyrad.tools.DecodeDate` | دالة |
| `دوكس_تولس_ديكود_نص` | `pyrad.tools.DecodeString` | دالة |
| `دوكس_تولس_ديكود_وكتيتس` | `pyrad.tools.DecodeOctets` | دالة |
| `دوكس_تولس_ديكود_يثير` | `pyrad.tools.DecodeEther` | دالة |
| `دوكس_تولس_ديكود_يف_يد` | `pyrad.tools.DecodeIfId` | دالة |
| `دوكس_تولس_ديكود_ينتيجير` | `pyrad.tools.DecodeInteger` | دالة |
| `دوكس_تولس_ديكود_ينتيجير_64` | `pyrad.tools.DecodeInteger64` | دالة |
| `دوكس_تولس_ينكود_I_بف_6_ادريس` | `pyrad.tools.EncodeIPv6Address` | دالة |
| `دوكس_تولس_ينكود_I_بف_6_بريفيكس` | `pyrad.tools.EncodeIPv6Prefix` | دالة |
| `دوكس_تولس_ينكود_اتر` | `pyrad.tools.EncodeAttr` | دالة |
| `دوكس_تولس_ينكود_ادريس` | `pyrad.tools.EncodeAddress` | دالة |
| `دوكس_تولس_ينكود_اسيند_بيناري` | `pyrad.tools.EncodeAscendBinary` | دالة |
| `دوكس_تولس_ينكود_تاريخ` | `pyrad.tools.EncodeDate` | دالة |
| `دوكس_تولس_ينكود_نص` | `pyrad.tools.EncodeString` | دالة |
| `دوكس_تولس_ينكود_وكتيتس` | `pyrad.tools.EncodeOctets` | دالة |
| `دوكس_تولس_ينكود_يثير` | `pyrad.tools.EncodeEther` | دالة |
| `دوكس_تولس_ينكود_يف_يد` | `pyrad.tools.EncodeIfId` | دالة |
| `دوكس_تولس_ينكود_ينتيجير` | `pyrad.tools.EncodeInteger` | دالة |
| `دوكس_تولس_ينكود_ينتيجير_64` | `pyrad.tools.EncodeInteger64` | دالة |
| `دوكس_ديكتفيل_قاموس_ملف` | `pyrad.dictfile.DictFile` | دالة |
| `دوكس_ديكتفيل_قاموس_ملف_سطر` | `pyrad.dictfile.DictFile.Line` | دالة |
| `دوكس_ديكتفيل_قاموس_ملف_ملف` | `pyrad.dictfile.DictFile.File` | دالة |
| `دوكس_ديكتيوناري_اتريبوت` | `pyrad.dictionary.Attribute` | دالة |
| `دوكس_ديكتيوناري_بارس_خطأ` | `pyrad.dictionary.ParseError` | دالة |
| `دوكس_ديكتيوناري_ديكتيوناري` | `pyrad.dictionary.Dictionary` | دالة |
| `دوكس_ديكتيوناري_ديكتيوناري_اقرأ_ديكتيوناري` | `pyrad.dictionary.Dictionary.ReadDictionary` | دالة |
| `دوكس_ديكتيوناري_ديكتيوناري_يملك_مفتاح` | `pyrad.dictionary.Dictionary.has_key` | دالة |
| `دوكس_سيرفير_اسينك_داتاجرام_بروتوكول_سيرفير` | `pyrad.server_async.DatagramProtocolServer` | دالة |
| `دوكس_سيرفير_اسينك_داتاجرام_بروتوكول_سيرفير_أغلق_ترانسبورت` | `pyrad.server_async.DatagramProtocolServer.close_transport` | دالة |
| `دوكس_سيرفير_اسينك_داتاجرام_بروتوكول_سيرفير_خطأ_ريسيفيد` | `pyrad.server_async.DatagramProtocolServer.error_received` | دالة |
| `دوكس_سيرفير_اسينك_داتاجرام_بروتوكول_سيرفير_داتاجرام_ريسيفيد` | `pyrad.server_async.DatagramProtocolServer.datagram_received` | دالة |
| `دوكس_سيرفير_اسينك_داتاجرام_بروتوكول_سيرفير_سيند_ريسبونس` | `pyrad.server_async.DatagramProtocolServer.send_response` | دالة |
| `دوكس_سيرفير_اسينك_داتاجرام_بروتوكول_سيرفير_كونيكتيون_لوست` | `pyrad.server_async.DatagramProtocolServer.connection_lost` | دالة |
| `دوكس_سيرفير_اسينك_داتاجرام_بروتوكول_سيرفير_كونيكتيون_ماد` | `pyrad.server_async.DatagramProtocolServer.connection_made` | دالة |
| `دوكس_سيرفير_اسينك_سيرفير_اسينك` | `pyrad.server_async.ServerAsync` | دالة |
| `دوكس_سيرفير_اسينك_سيرفير_اسينك_إنشاء_ريبلي_باكيت` | `pyrad.server_async.ServerAsync.CreateReplyPacket` | دالة |
| `دوكس_سيرفير_اسينك_سيرفير_اسينك_دينيتياليز_ترانسبورتس` | `pyrad.server_async.ServerAsync.deinitialize_transports` | دالة |
| `دوكس_سيرفير_اسينك_سيرفير_اسينك_هاندل_اكت_باكيت` | `pyrad.server_async.ServerAsync.handle_acct_packet` | دالة |
| `دوكس_سيرفير_اسينك_سيرفير_اسينك_هاندل_اوث_باكيت` | `pyrad.server_async.ServerAsync.handle_auth_packet` | دالة |
| `دوكس_سيرفير_اسينك_سيرفير_اسينك_هاندل_ديسكونيكت_باكيت` | `pyrad.server_async.ServerAsync.handle_disconnect_packet` | دالة |
| `دوكس_سيرفير_اسينك_سيرفير_اسينك_هاندل_كو_باكيت` | `pyrad.server_async.ServerAsync.handle_coa_packet` | دالة |
| `دوكس_سيرفير_اسينك_سيرفير_اسينك_ينيتياليز_ترانسبورتس` | `pyrad.server_async.ServerAsync.initialize_transports` | دالة |
| `دوكس_سيرفير_اسينك_سيرفير_نوع` | `pyrad.server_async.ServerType` | دالة |
| `دوكس_سيرفير_تشيك_ميساج_اوثينتيكاتور` | `pyrad.server.CheckMessageAuthenticator` | دالة |
| `دوكس_سيرفير_ريموت_هوست` | `pyrad.server.RemoteHost` | دالة |
| `دوكس_سيرفير_سيرفير` | `pyrad.server.Server` | دالة |
| `دوكس_سيرفير_سيرفير_إنشاء_ريبلي_باكيت` | `pyrad.server.Server.CreateReplyPacket` | دالة |
| `دوكس_سيرفير_سيرفير_باكيت_خطأ` | `pyrad.server.ServerPacketError` | دالة |
| `دوكس_سيرفير_سيرفير_بيند_إلى_ادريس` | `pyrad.server.Server.BindToAddress` | دالة |
| `دوكس_سيرفير_سيرفير_شغّل` | `pyrad.server.Server.Run` | دالة |
| `دوكس_سيرفير_سيرفير_هاندل_اكت_باكيت` | `pyrad.server.Server.HandleAcctPacket` | دالة |
| `دوكس_سيرفير_سيرفير_هاندل_اوث_باكيت` | `pyrad.server.Server.HandleAuthPacket` | دالة |
| `دوكس_سيرفير_سيرفير_هاندل_ديسكونيكت_باكيت` | `pyrad.server.Server.HandleDisconnectPacket` | دالة |
| `دوكس_سيرفير_سيرفير_هاندل_كو_باكيت` | `pyrad.server.Server.HandleCoaPacket` | دالة |
| `دوكس_كلينت_اسينك_داتاجرام_بروتوكول_كلينت` | `pyrad.client_async.DatagramProtocolClient` | دالة |
| `دوكس_كلينت_اسينك_داتاجرام_بروتوكول_كلينت_أغلق_ترانسبورت` | `pyrad.client_async.DatagramProtocolClient.close_transport` | دالة |
| `دوكس_كلينت_اسينك_داتاجرام_بروتوكول_كلينت_إنشاء_يد` | `pyrad.client_async.DatagramProtocolClient.create_id` | دالة |
| `دوكس_كلينت_اسينك_داتاجرام_بروتوكول_كلينت_خطأ_ريسيفيد` | `pyrad.client_async.DatagramProtocolClient.error_received` | دالة |
| `دوكس_كلينت_اسينك_داتاجرام_بروتوكول_كلينت_داتاجرام_ريسيفيد` | `pyrad.client_async.DatagramProtocolClient.datagram_received` | دالة |
| `دوكس_كلينت_اسينك_داتاجرام_بروتوكول_كلينت_سيند_باكيت` | `pyrad.client_async.DatagramProtocolClient.send_packet` | دالة |
| `دوكس_كلينت_اسينك_داتاجرام_بروتوكول_كلينت_كونيكتيون_لوست` | `pyrad.client_async.DatagramProtocolClient.connection_lost` | دالة |
| `دوكس_كلينت_اسينك_داتاجرام_بروتوكول_كلينت_كونيكتيون_ماد` | `pyrad.client_async.DatagramProtocolClient.connection_made` | دالة |
| `دوكس_كلينت_اسينك_كلينت_اسينك` | `pyrad.client_async.ClientAsync` | دالة |
| `دوكس_كلينت_اسينك_كلينت_اسينك_إنشاء_اكت_باكيت` | `pyrad.client_async.ClientAsync.CreateAcctPacket` | دالة |
| `دوكس_كلينت_اسينك_كلينت_اسينك_إنشاء_اوث_باكيت` | `pyrad.client_async.ClientAsync.CreateAuthPacket` | دالة |
| `دوكس_كلينت_اسينك_كلينت_اسينك_إنشاء_باكيت` | `pyrad.client_async.ClientAsync.CreatePacket` | دالة |
| `دوكس_كلينت_اسينك_كلينت_اسينك_إنشاء_كو_A_باكيت` | `pyrad.client_async.ClientAsync.CreateCoAPacket` | دالة |
| `دوكس_كلينت_اسينك_كلينت_اسينك_دينيتياليز_ترانسبورتس` | `pyrad.client_async.ClientAsync.deinitialize_transports` | دالة |
| `دوكس_كلينت_اسينك_كلينت_اسينك_سيند_باكيت` | `pyrad.client_async.ClientAsync.SendPacket` | دالة |
| `دوكس_كلينت_اسينك_كلينت_اسينك_ينيتياليز_ترانسبورتس` | `pyrad.client_async.ClientAsync.initialize_transports` | دالة |
| `دوكس_كلينت_كلينت` | `pyrad.client.Client` | دالة |
| `دوكس_كلينت_كلينت_إنشاء_اكت_باكيت` | `pyrad.client.Client.CreateAcctPacket` | دالة |
| `دوكس_كلينت_كلينت_إنشاء_اوث_باكيت` | `pyrad.client.Client.CreateAuthPacket` | دالة |
| `دوكس_كلينت_كلينت_إنشاء_كو_A_باكيت` | `pyrad.client.Client.CreateCoAPacket` | دالة |
| `دوكس_كلينت_كلينت_بيند` | `pyrad.client.Client.bind` | دالة |
| `دوكس_كلينت_كلينت_سيند_باكيت` | `pyrad.client.Client.SendPacket` | دالة |
| `دوكس_كلينت_مهلة` | `pyrad.client.Timeout` | دالة |
| `دوكس_هوست_هوست` | `pyrad.host.Host` | دالة |
| `دوكس_هوست_هوست_إنشاء_اكت_باكيت` | `pyrad.host.Host.CreateAcctPacket` | دالة |
| `دوكس_هوست_هوست_إنشاء_اوث_باكيت` | `pyrad.host.Host.CreateAuthPacket` | دالة |
| `دوكس_هوست_هوست_إنشاء_باكيت` | `pyrad.host.Host.CreatePacket` | دالة |
| `دوكس_هوست_هوست_إنشاء_كو_A_باكيت` | `pyrad.host.Host.CreateCoAPacket` | دالة |
| `دوكس_هوست_هوست_سيند_باكيت` | `pyrad.host.Host.SendPacket` | دالة |
| `دوكس_هوست_هوست_سيند_ريبلي_باكيت` | `pyrad.host.Host.SendReplyPacket` | دالة |
| `دوكس_كلينت_EAP_CODE_ريسبونس` | `pyrad.client.EAP_CODE_RESPONSE` | ثابت |
| `دوكس_كلينت_EAP_CODE_ريكويست` | `pyrad.client.EAP_CODE_REQUEST` | ثابت |
| `دوكس_كلينت_EAP_TYPE_MD5` | `pyrad.client.EAP_TYPE_MD5` | ثابت |
| `دوكس_كلينت_EAP_TYPE_يدينتيتي` | `pyrad.client.EAP_TYPE_IDENTITY` | ثابت |
