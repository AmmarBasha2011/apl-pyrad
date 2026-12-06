"""مولّد تلقائياً — مكتبة pyrad لـ APL.

مكتبة pyrad — مكتبة docs للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyrad، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYRAD_FUNCS = {
    "دوكس_باكيت_إنشاء_ID": "pyrad.packet.CreateID",
    "دوكس_باكيت_اكت_باكيت": "pyrad.packet.AcctPacket",
    "دوكس_باكيت_اكت_باكيت_إنشاء_ريبلي": "pyrad.packet.AcctPacket.CreateReply",
    "دوكس_باكيت_اكت_باكيت_ريكويست_باكيت": "pyrad.packet.AcctPacket.RequestPacket",
    "دوكس_باكيت_اكت_باكيت_فيريفي_اكت_ريكويست": "pyrad.packet.AcctPacket.VerifyAcctRequest",
    "دوكس_باكيت_اوث_باكيت": "pyrad.packet.AuthPacket",
    "دوكس_باكيت_اوث_باكيت_إنشاء_ريبلي": "pyrad.packet.AuthPacket.CreateReply",
    "دوكس_باكيت_اوث_باكيت_بو_ديكريبت": "pyrad.packet.AuthPacket.PwDecrypt",
    "دوكس_باكيت_اوث_باكيت_بو_كريبت": "pyrad.packet.AuthPacket.PwCrypt",
    "دوكس_باكيت_اوث_باكيت_ريكويست_باكيت": "pyrad.packet.AuthPacket.RequestPacket",
    "دوكس_باكيت_اوث_باكيت_فيريفي_اوث_ريكويست": "pyrad.packet.AuthPacket.VerifyAuthRequest",
    "دوكس_باكيت_اوث_باكيت_فيريفي_تشاب_باسود": "pyrad.packet.AuthPacket.VerifyChapPasswd",
    "دوكس_باكيت_باكيت": "pyrad.packet.Packet",
    "دوكس_باكيت_باكيت_أضف_اتريبوت": "pyrad.packet.Packet.AddAttribute",
    "دوكس_باكيت_باكيت_أضف_ميساج_اوثينتيكاتور": "pyrad.packet.Packet.add_message_authenticator",
    "دوكس_باكيت_باكيت_إنشاء_ID": "pyrad.packet.Packet.CreateID",
    "دوكس_باكيت_باكيت_إنشاء_اوثينتيكاتور": "pyrad.packet.Packet.CreateAuthenticator",
    "دوكس_باكيت_باكيت_إنشاء_ريبلي": "pyrad.packet.Packet.CreateReply",
    "دوكس_باكيت_باكيت_جلب": "pyrad.packet.Packet.get",
    "دوكس_باكيت_باكيت_جلب_ميساج_اوثينتيكاتور": "pyrad.packet.Packet.get_message_authenticator",
    "دوكس_باكيت_باكيت_خطأ": "pyrad.packet.PacketError",
    "دوكس_باكيت_باكيت_ديكود_باكيت": "pyrad.packet.Packet.DecodePacket",
    "دوكس_باكيت_باكيت_ريبلي_باكيت": "pyrad.packet.Packet.ReplyPacket",
    "دوكس_باكيت_باكيت_سالت_ديكريبت": "pyrad.packet.Packet.SaltDecrypt",
    "دوكس_باكيت_باكيت_سالت_كريبت": "pyrad.packet.Packet.SaltCrypt",
    "دوكس_باكيت_باكيت_فيريفي_ريبلي": "pyrad.packet.Packet.VerifyReply",
    "دوكس_باكيت_باكيت_فيريفي_ميساج_اوثينتيكاتور": "pyrad.packet.Packet.verify_message_authenticator",
    "دوكس_باكيت_باكيت_مفاتيح": "pyrad.packet.Packet.keys",
    "دوكس_باكيت_باكيت_يملك_مفتاح": "pyrad.packet.Packet.has_key",
    "دوكس_باكيت_كو_A_باكيت": "pyrad.packet.CoAPacket",
    "دوكس_باكيت_كو_A_باكيت_إنشاء_ريبلي": "pyrad.packet.CoAPacket.CreateReply",
    "دوكس_باكيت_كو_A_باكيت_ريكويست_باكيت": "pyrad.packet.CoAPacket.RequestPacket",
    "دوكس_باكيت_كو_A_باكيت_فيريفي_كو_A_ريكويست": "pyrad.packet.CoAPacket.VerifyCoARequest",
    "دوكس_بروكسي_بروكسي": "pyrad.proxy.Proxy",
    "دوكس_بيديكت_بي_قاموس": "pyrad.bidict.BiDict",
    "دوكس_بيديكت_بي_قاموس_أضف": "pyrad.bidict.BiDict.Add",
    "دوكس_بيديكت_بي_قاموس_جلب_باكوارد": "pyrad.bidict.BiDict.GetBackward",
    "دوكس_بيديكت_بي_قاموس_جلب_فوروارد": "pyrad.bidict.BiDict.GetForward",
    "دوكس_بيديكت_بي_قاموس_يملك_باكوارد": "pyrad.bidict.BiDict.HasBackward",
    "دوكس_بيديكت_بي_قاموس_يملك_فوروارد": "pyrad.bidict.BiDict.HasForward",
    "دوكس_تولس_ديكود_I_بف_6_ادريس": "pyrad.tools.DecodeIPv6Address",
    "دوكس_تولس_ديكود_I_بف_6_بريفيكس": "pyrad.tools.DecodeIPv6Prefix",
    "دوكس_تولس_ديكود_اتر": "pyrad.tools.DecodeAttr",
    "دوكس_تولس_ديكود_ادريس": "pyrad.tools.DecodeAddress",
    "دوكس_تولس_ديكود_اسيند_بيناري": "pyrad.tools.DecodeAscendBinary",
    "دوكس_تولس_ديكود_تاريخ": "pyrad.tools.DecodeDate",
    "دوكس_تولس_ديكود_نص": "pyrad.tools.DecodeString",
    "دوكس_تولس_ديكود_وكتيتس": "pyrad.tools.DecodeOctets",
    "دوكس_تولس_ديكود_يثير": "pyrad.tools.DecodeEther",
    "دوكس_تولس_ديكود_يف_يد": "pyrad.tools.DecodeIfId",
    "دوكس_تولس_ديكود_ينتيجير": "pyrad.tools.DecodeInteger",
    "دوكس_تولس_ديكود_ينتيجير_64": "pyrad.tools.DecodeInteger64",
    "دوكس_تولس_ينكود_I_بف_6_ادريس": "pyrad.tools.EncodeIPv6Address",
    "دوكس_تولس_ينكود_I_بف_6_بريفيكس": "pyrad.tools.EncodeIPv6Prefix",
    "دوكس_تولس_ينكود_اتر": "pyrad.tools.EncodeAttr",
    "دوكس_تولس_ينكود_ادريس": "pyrad.tools.EncodeAddress",
    "دوكس_تولس_ينكود_اسيند_بيناري": "pyrad.tools.EncodeAscendBinary",
    "دوكس_تولس_ينكود_تاريخ": "pyrad.tools.EncodeDate",
    "دوكس_تولس_ينكود_نص": "pyrad.tools.EncodeString",
    "دوكس_تولس_ينكود_وكتيتس": "pyrad.tools.EncodeOctets",
    "دوكس_تولس_ينكود_يثير": "pyrad.tools.EncodeEther",
    "دوكس_تولس_ينكود_يف_يد": "pyrad.tools.EncodeIfId",
    "دوكس_تولس_ينكود_ينتيجير": "pyrad.tools.EncodeInteger",
    "دوكس_تولس_ينكود_ينتيجير_64": "pyrad.tools.EncodeInteger64",
    "دوكس_ديكتفيل_قاموس_ملف": "pyrad.dictfile.DictFile",
    "دوكس_ديكتفيل_قاموس_ملف_سطر": "pyrad.dictfile.DictFile.Line",
    "دوكس_ديكتفيل_قاموس_ملف_ملف": "pyrad.dictfile.DictFile.File",
    "دوكس_ديكتيوناري_اتريبوت": "pyrad.dictionary.Attribute",
    "دوكس_ديكتيوناري_بارس_خطأ": "pyrad.dictionary.ParseError",
    "دوكس_ديكتيوناري_ديكتيوناري": "pyrad.dictionary.Dictionary",
    "دوكس_ديكتيوناري_ديكتيوناري_اقرأ_ديكتيوناري": "pyrad.dictionary.Dictionary.ReadDictionary",
    "دوكس_ديكتيوناري_ديكتيوناري_يملك_مفتاح": "pyrad.dictionary.Dictionary.has_key",
    "دوكس_سيرفير_اسينك_داتاجرام_بروتوكول_سيرفير": "pyrad.server_async.DatagramProtocolServer",
    "دوكس_سيرفير_اسينك_داتاجرام_بروتوكول_سيرفير_أغلق_ترانسبورت": "pyrad.server_async.DatagramProtocolServer.close_transport",
    "دوكس_سيرفير_اسينك_داتاجرام_بروتوكول_سيرفير_خطأ_ريسيفيد": "pyrad.server_async.DatagramProtocolServer.error_received",
    "دوكس_سيرفير_اسينك_داتاجرام_بروتوكول_سيرفير_داتاجرام_ريسيفيد": "pyrad.server_async.DatagramProtocolServer.datagram_received",
    "دوكس_سيرفير_اسينك_داتاجرام_بروتوكول_سيرفير_سيند_ريسبونس": "pyrad.server_async.DatagramProtocolServer.send_response",
    "دوكس_سيرفير_اسينك_داتاجرام_بروتوكول_سيرفير_كونيكتيون_لوست": "pyrad.server_async.DatagramProtocolServer.connection_lost",
    "دوكس_سيرفير_اسينك_داتاجرام_بروتوكول_سيرفير_كونيكتيون_ماد": "pyrad.server_async.DatagramProtocolServer.connection_made",
    "دوكس_سيرفير_اسينك_سيرفير_اسينك": "pyrad.server_async.ServerAsync",
    "دوكس_سيرفير_اسينك_سيرفير_اسينك_إنشاء_ريبلي_باكيت": "pyrad.server_async.ServerAsync.CreateReplyPacket",
    "دوكس_سيرفير_اسينك_سيرفير_اسينك_دينيتياليز_ترانسبورتس": "pyrad.server_async.ServerAsync.deinitialize_transports",
    "دوكس_سيرفير_اسينك_سيرفير_اسينك_هاندل_اكت_باكيت": "pyrad.server_async.ServerAsync.handle_acct_packet",
    "دوكس_سيرفير_اسينك_سيرفير_اسينك_هاندل_اوث_باكيت": "pyrad.server_async.ServerAsync.handle_auth_packet",
    "دوكس_سيرفير_اسينك_سيرفير_اسينك_هاندل_ديسكونيكت_باكيت": "pyrad.server_async.ServerAsync.handle_disconnect_packet",
    "دوكس_سيرفير_اسينك_سيرفير_اسينك_هاندل_كو_باكيت": "pyrad.server_async.ServerAsync.handle_coa_packet",
    "دوكس_سيرفير_اسينك_سيرفير_اسينك_ينيتياليز_ترانسبورتس": "pyrad.server_async.ServerAsync.initialize_transports",
    "دوكس_سيرفير_اسينك_سيرفير_نوع": "pyrad.server_async.ServerType",
    "دوكس_سيرفير_تشيك_ميساج_اوثينتيكاتور": "pyrad.server.CheckMessageAuthenticator",
    "دوكس_سيرفير_ريموت_هوست": "pyrad.server.RemoteHost",
    "دوكس_سيرفير_سيرفير": "pyrad.server.Server",
    "دوكس_سيرفير_سيرفير_إنشاء_ريبلي_باكيت": "pyrad.server.Server.CreateReplyPacket",
    "دوكس_سيرفير_سيرفير_باكيت_خطأ": "pyrad.server.ServerPacketError",
    "دوكس_سيرفير_سيرفير_بيند_إلى_ادريس": "pyrad.server.Server.BindToAddress",
    "دوكس_سيرفير_سيرفير_شغّل": "pyrad.server.Server.Run",
    "دوكس_سيرفير_سيرفير_هاندل_اكت_باكيت": "pyrad.server.Server.HandleAcctPacket",
    "دوكس_سيرفير_سيرفير_هاندل_اوث_باكيت": "pyrad.server.Server.HandleAuthPacket",
    "دوكس_سيرفير_سيرفير_هاندل_ديسكونيكت_باكيت": "pyrad.server.Server.HandleDisconnectPacket",
    "دوكس_سيرفير_سيرفير_هاندل_كو_باكيت": "pyrad.server.Server.HandleCoaPacket",
    "دوكس_كلينت_اسينك_داتاجرام_بروتوكول_كلينت": "pyrad.client_async.DatagramProtocolClient",
    "دوكس_كلينت_اسينك_داتاجرام_بروتوكول_كلينت_أغلق_ترانسبورت": "pyrad.client_async.DatagramProtocolClient.close_transport",
    "دوكس_كلينت_اسينك_داتاجرام_بروتوكول_كلينت_إنشاء_يد": "pyrad.client_async.DatagramProtocolClient.create_id",
    "دوكس_كلينت_اسينك_داتاجرام_بروتوكول_كلينت_خطأ_ريسيفيد": "pyrad.client_async.DatagramProtocolClient.error_received",
    "دوكس_كلينت_اسينك_داتاجرام_بروتوكول_كلينت_داتاجرام_ريسيفيد": "pyrad.client_async.DatagramProtocolClient.datagram_received",
    "دوكس_كلينت_اسينك_داتاجرام_بروتوكول_كلينت_سيند_باكيت": "pyrad.client_async.DatagramProtocolClient.send_packet",
    "دوكس_كلينت_اسينك_داتاجرام_بروتوكول_كلينت_كونيكتيون_لوست": "pyrad.client_async.DatagramProtocolClient.connection_lost",
    "دوكس_كلينت_اسينك_داتاجرام_بروتوكول_كلينت_كونيكتيون_ماد": "pyrad.client_async.DatagramProtocolClient.connection_made",
    "دوكس_كلينت_اسينك_كلينت_اسينك": "pyrad.client_async.ClientAsync",
    "دوكس_كلينت_اسينك_كلينت_اسينك_إنشاء_اكت_باكيت": "pyrad.client_async.ClientAsync.CreateAcctPacket",
    "دوكس_كلينت_اسينك_كلينت_اسينك_إنشاء_اوث_باكيت": "pyrad.client_async.ClientAsync.CreateAuthPacket",
    "دوكس_كلينت_اسينك_كلينت_اسينك_إنشاء_باكيت": "pyrad.client_async.ClientAsync.CreatePacket",
    "دوكس_كلينت_اسينك_كلينت_اسينك_إنشاء_كو_A_باكيت": "pyrad.client_async.ClientAsync.CreateCoAPacket",
    "دوكس_كلينت_اسينك_كلينت_اسينك_دينيتياليز_ترانسبورتس": "pyrad.client_async.ClientAsync.deinitialize_transports",
    "دوكس_كلينت_اسينك_كلينت_اسينك_سيند_باكيت": "pyrad.client_async.ClientAsync.SendPacket",
    "دوكس_كلينت_اسينك_كلينت_اسينك_ينيتياليز_ترانسبورتس": "pyrad.client_async.ClientAsync.initialize_transports",
    "دوكس_كلينت_كلينت": "pyrad.client.Client",
    "دوكس_كلينت_كلينت_إنشاء_اكت_باكيت": "pyrad.client.Client.CreateAcctPacket",
    "دوكس_كلينت_كلينت_إنشاء_اوث_باكيت": "pyrad.client.Client.CreateAuthPacket",
    "دوكس_كلينت_كلينت_إنشاء_كو_A_باكيت": "pyrad.client.Client.CreateCoAPacket",
    "دوكس_كلينت_كلينت_بيند": "pyrad.client.Client.bind",
    "دوكس_كلينت_كلينت_سيند_باكيت": "pyrad.client.Client.SendPacket",
    "دوكس_كلينت_مهلة": "pyrad.client.Timeout",
    "دوكس_هوست_هوست": "pyrad.host.Host",
    "دوكس_هوست_هوست_إنشاء_اكت_باكيت": "pyrad.host.Host.CreateAcctPacket",
    "دوكس_هوست_هوست_إنشاء_اوث_باكيت": "pyrad.host.Host.CreateAuthPacket",
    "دوكس_هوست_هوست_إنشاء_باكيت": "pyrad.host.Host.CreatePacket",
    "دوكس_هوست_هوست_إنشاء_كو_A_باكيت": "pyrad.host.Host.CreateCoAPacket",
    "دوكس_هوست_هوست_سيند_باكيت": "pyrad.host.Host.SendPacket",
    "دوكس_هوست_هوست_سيند_ريبلي_باكيت": "pyrad.host.Host.SendReplyPacket",
}

PYRAD_CONSTS = {
    "دوكس_كلينت_EAP_CODE_ريسبونس": "pyrad.client.EAP_CODE_RESPONSE",
    "دوكس_كلينت_EAP_CODE_ريكويست": "pyrad.client.EAP_CODE_REQUEST",
    "دوكس_كلينت_EAP_TYPE_MD5": "pyrad.client.EAP_TYPE_MD5",
    "دوكس_كلينت_EAP_TYPE_يدينتيتي": "pyrad.client.EAP_TYPE_IDENTITY",
}

IMPORT_MODULES = ['pyrad', 'pyrad.bidict', 'pyrad.client', 'pyrad.client_async', 'pyrad.dictfile', 'pyrad.dictionary', 'pyrad.host', 'pyrad.packet', 'pyrad.proxy', 'pyrad.server', 'pyrad.server_async', 'pyrad.tools']
IMPORT_CHECK = r"(?<![\w.])(?:pyrad)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYRAD_HELP = [
    "# pyrad - مكتبة pyrad — مكتبة docs للغة APL للغة APL",
]

_PYRAD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyrad_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYRAD_CONSTS:
        return PYRAD_CONSTS[word]
    if word in PYRAD_FUNCS:
        return PYRAD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYRAD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYRAD_TOKEN.sub(_pyrad_replace, text)
