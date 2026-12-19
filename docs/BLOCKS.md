# Block reference

All 419 Automate blocks (Automate 1.54.0): YAML field names, what they accept, choices with their stored values, the app's defaults, and a template. Each entry links to LlamaLab's official description of the block.

Field values: arrows take a block id/label; `'=...'` is an expression; choices accept the stored value or its title. See [AUTHORING.md](AUTHORING.md).

- **Flow**: [FailureCatch](#failurecatch), [FiberStop](#fiberstop), [FiberStopped](#fiberstopped), [FlowBeginning](#flowbeginning), [FlowBeginningPick](#flowbeginningpick), [FlowPick](#flowpick), [FlowStart](#flowstart), [FlowStop](#flowstop), [Fork](#fork), [Goto](#goto), [Label](#label), [LogAppend](#logappend), [Subroutine](#subroutine)
- **General**: [AndroidVersion](#androidversion), [ArrayAdd](#arrayadd), [ArrayRemove](#arrayremove), [ArraySet](#arrayset), [DestructuringAssign](#destructuringassign), [DictionaryPut](#dictionaryput), [DictionaryRemove](#dictionaryremove), [ExpressionDecision](#expressiondecision), [ForEach](#foreach), [VariableAssign](#variableassign)
- **Concurrency**: [AtomicAdd](#atomicadd), [AtomicClearAll](#atomicclearall), [AtomicCompareAndStore](#atomiccompareandstore), [AtomicLoad](#atomicload), [AtomicStore](#atomicstore), [VariablesGive](#variablesgive), [VariablesTake](#variablestake)
- **Date & time**: [DatePick](#datepick), [Delay](#delay), [DurationPick](#durationpick), [TimeAwait](#timeawait), [TimePick](#timepick), [TimeWindow](#timewindow), [TimeZoneGet](#timezoneget), [TimeZoneSet](#timezoneset)
- **Interface**: [AccessibilityButton](#accessibilitybutton), [AppWidgetConfigure](#appwidgetconfigure), [AssistRequest](#assistrequest), [AttentionLight](#attentionlight), [CarModeEnabled](#carmodeenabled), [CarModeSetState](#carmodesetstate), [ClipboardGet](#clipboardget), [ClipboardSet](#clipboardset), [ColorPick](#colorpick), [DeviceDocked](#devicedocked), [DeviceLock](#devicelock), [DeviceSecure](#devicesecure), [DeviceUnlocked](#deviceunlocked), [DialogChoice](#dialogchoice), [DialogConfirm](#dialogconfirm), [DialogInput](#dialoginput), [DialogMessage](#dialogmessage), [DialogNumber](#dialognumber), [DialogWeb](#dialogweb), [DisplayMetricsGet](#displaymetricsget), [DisplayOn](#displayon), [DisplayQuery](#displayquery), [DreamCreated](#dreamcreated), [DreamSetup](#dreamsetup), [FeatureUsage](#featureusage), [FingerprintGesture](#fingerprintgesture), [FloatingButtonShow](#floatingbuttonshow), [Fullscreen](#fullscreen), [HardwareKeyboardVisible](#hardwarekeyboardvisible), [IconPick](#iconpick), [InspectLayout](#inspectlayout), [InspectTextEdit](#inspecttextedit), [Interact](#interact), [InteractTouch](#interacttouch), [InterfaceAdapterUpdate](#interfaceadapterupdate), [InterfaceClicked](#interfaceclicked), [InterfaceItemRequest](#interfaceitemrequest), [InterfaceLayoutUpdate](#interfacelayoutupdate), [InterfaceRequest](#interfacerequest), [KeyPressed](#keypressed), [KeySend](#keysend), [KeySendCharacters](#keysendcharacters), [MediaButton](#mediabutton), [NightModeEnabled](#nightmodeenabled), [NightModeSetState](#nightmodesetstate), [NotificationAction](#notificationaction), [NotificationCancel](#notificationcancel), [NotificationChannelPick](#notificationchannelpick), [NotificationInteract](#notificationinteract), [NotificationPosted](#notificationposted), [NotificationShow](#notificationshow), [NotificationSnooze](#notificationsnooze), [PasswordFailed](#passwordfailed), [ProcessText](#processtext), [ProcessTextResult](#processtextresult), [QuickSettingsTileShow](#quicksettingstileshow), [ScreenLockSetState](#screenlocksetstate), [ScreenOrientation](#screenorientation), [ScreenOrientationSet](#screenorientationset), [SoftwareKeyboardVisible](#softwarekeyboardvisible), [SplitScreenModeEnabled](#splitscreenmodeenabled), [ToastPosted](#toastposted), [ToastShow](#toastshow), [WallpaperCreated](#wallpapercreated), [WallpaperSetup](#wallpapersetup), [WiredHeadset](#wiredheadset)
- **Apps**: [ActivityStart](#activitystart), [ActivityStartResult](#activitystartresult), [ActivityStartVoice](#activitystartvoice), [AdbProtocolSet](#adbprotocolset), [AdbShellCommand](#adbshellcommand), [AlternativeLaunch](#alternativelaunch), [AppClearCache](#appclearcache), [AppForeground](#appforeground), [AppInstalled](#appinstalled), [AppKill](#appkill), [AppKillBackground](#appkillbackground), [AppList](#applist), [AppNotificationsEnabled](#appnotificationsenabled), [AppNotificationsPriorityGet](#appnotificationspriorityget), [AppNotificationsPrioritySet](#appnotificationspriorityset), [AppNotificationsSetState](#appnotificationssetstate), [AppNotificationsVisibilityGet](#appnotificationsvisibilityget), [AppNotificationsVisibilitySet](#appnotificationsvisibilityset), [AppOpMode](#appopmode), [AppOpModeSet](#appopmodeset), [AppPick](#apppick), [AppUsage](#appusage), [BroadcastReceive](#broadcastreceive), [BroadcastSend](#broadcastsend), [BroadcastSendOrdered](#broadcastsendordered), [GoogleAssistantAction](#googleassistantaction), [LogAwait](#logawait), [PlugInCondition](#plugincondition), [PlugInEvent](#pluginevent), [PlugInSetting](#pluginsetting), [PreferredActivity](#preferredactivity), [ProfileQuietModeEnabled](#profilequietmodeenabled), [ProfileQuietModeRequest](#profilequietmoderequest), [ResolveActivity](#resolveactivity), [ResolveReceiver](#resolvereceiver), [ResolveService](#resolveservice), [ServiceStart](#servicestart), [ShellCommand](#shellcommand), [ShellCommandPrivileged](#shellcommandprivileged), [ShellCommandSuperuser](#shellcommandsuperuser), [ShortcutPin](#shortcutpin), [ShortcutStart](#shortcutstart), [ShortcutUpdate](#shortcutupdate)
- **Connectivity**: [AirplaneModeEnabled](#airplanemodeenabled), [AirplaneModeSetState](#airplanemodesetstate), [BluetoothDeviceBondCreate](#bluetoothdevicebondcreate), [BluetoothDeviceBondRemove](#bluetoothdevicebondremove), [BluetoothDeviceConnect](#bluetoothdeviceconnect), [BluetoothDeviceConnected](#bluetoothdeviceconnected), [BluetoothDeviceDisconnect](#bluetoothdevicedisconnect), [BluetoothDevicePick](#bluetoothdevicepick), [BluetoothDeviceScan](#bluetoothdevicescan), [BluetoothEnabled](#bluetoothenabled), [BluetoothGattRead](#bluetoothgattread), [BluetoothSetState](#bluetoothsetstate), [BluetoothTetherEnabled](#bluetoothtetherenabled), [BluetoothTetherSetState](#bluetoothtethersetstate), [DataNetworkDefault](#datanetworkdefault), [DataUsage](#datausage), [EthernetTetherSetState](#ethernettethersetstate), [HttpAcceptTcp](#httpaccepttcp), [HttpRequest](#httprequest), [HttpResponse](#httpresponse), [InfraredTransmit](#infraredtransmit), [MobileDataEnabled](#mobiledataenabled), [MobileDataNetworkType](#mobiledatanetworktype), [MobileDataSetState](#mobiledatasetstate), [NetworkConnected](#networkconnected), [NetworkThroughput](#networkthroughput), [NetworkType](#networktype), [NfcEnabled](#nfcenabled), [NfcSetState](#nfcsetstate), [NfcTagScanned](#nfctagscanned), [NfcTagWrite](#nfctagwrite), [NsdDiscover](#nsddiscover), [Ping](#ping), [RestrictBackgroundDataEnabled](#restrictbackgrounddataenabled), [RestrictBackgroundDataSetState](#restrictbackgrounddatasetstate), [UsbConfigured](#usbconfigured), [UsbDeviceAttached](#usbdeviceattached), [UsbFunctionSet](#usbfunctionset), [UsbTetherEnabled](#usbtetherenabled), [UsbTetherSetState](#usbtethersetstate), [WakeOnLanSend](#wakeonlansend), [WifiApClientsConnected](#wifiapclientsconnected), [WifiApEnabled](#wifiapenabled), [WifiApSetState](#wifiapsetstate), [WifiEnabled](#wifienabled), [WifiNetworkConnect](#wifinetworkconnect), [WifiNetworkConnected](#wifinetworkconnected), [WifiNetworkPick](#wifinetworkpick), [WifiNetworkScan](#wifinetworkscan), [WifiSetState](#wifisetstate), [WifiSignalLevel](#wifisignallevel)
- **Messaging**: [CloudMessageReceive](#cloudmessagereceive), [CloudMessageSend](#cloudmessagesend), [ComposeEmail](#composeemail), [ComposeMms](#composemms), [ComposeSms](#composesms), [EmailSend](#emailsend), [GmailSend](#gmailsend), [GmailUnreadCount](#gmailunreadcount), [MmsSend](#mmssend), [SmsReceived](#smsreceived), [SmsSend](#smssend), [SmsSent](#smssent)
- **Telephony**: [CallAnswer](#callanswer), [CallEnd](#callend), [CallIncoming](#callincoming), [CallNumber](#callnumber), [CallOutgoing](#calloutgoing), [CallScreening](#callscreening), [CallScreeningResponse](#callscreeningresponse), [CallState](#callstate), [CellSignalLevel](#cellsignallevel), [CellSiteNear](#cellsitenear), [CellSitePick](#cellsitepick), [DialNumber](#dialnumber), [DtmfTonePlay](#dtmftoneplay), [DtmfToneStop](#dtmftonestop), [MobileNetworkPreferred](#mobilenetworkpreferred), [MobileNetworkPreferredSet](#mobilenetworkpreferredset), [MobileOperator](#mobileoperator), [MobileServiceState](#mobileservicestate), [RingerSilence](#ringersilence), [Roaming](#roaming), [SubscriptionDefaultGet](#subscriptiondefaultget), [SubscriptionDefaultSet](#subscriptiondefaultset), [SubscriptionPick](#subscriptionpick), [SubscriptionSetState](#subscriptionsetstate), [UssdRequest](#ussdrequest)
- **File & storage**: [FileApkExtract](#fileapkextract), [FileCopy](#filecopy), [FileDelete](#filedelete), [FileExists](#fileexists), [FileList](#filelist), [FileMakeDirectory](#filemakedirectory), [FileMonitor](#filemonitor), [FileMove](#filemove), [FileMultipartExtract](#filemultipartextract), [FilePick](#filepick), [FileRead](#fileread), [FileWrite](#filewrite), [FtpDelete](#ftpdelete), [FtpDownload](#ftpdownload), [FtpList](#ftplist), [FtpMakeDirectory](#ftpmakedirectory), [FtpUpload](#ftpupload), [GDriveDelete](#gdrivedelete), [GDriveDownload](#gdrivedownload), [GDriveFileExists](#gdrivefileexists), [GDriveList](#gdrivelist), [GDriveMakeDirectory](#gdrivemakedirectory), [GDriveShare](#gdriveshare), [GDriveUpload](#gdriveupload), [OneDriveDelete](#onedrivedelete), [OneDriveDownload](#onedrivedownload), [OneDriveFileExists](#onedrivefileexists), [OneDriveList](#onedrivelist), [OneDriveMakeDirectory](#onedrivemakedirectory), [OneDriveUpload](#onedriveupload), [StorageMediaMounted](#storagemediamounted), [StorageSpace](#storagespace), [StorageVolumeList](#storagevolumelist), [ZipCompress](#zipcompress), [ZipExtract](#zipextract), [ZipList](#ziplist)
- **Content**: [AccountGenericAdd](#accountgenericadd), [AccountPick](#accountpick), [AccountSyncEnabled](#accountsyncenabled), [AccountSyncRequest](#accountsyncrequest), [AccountSyncSetState](#accountsyncsetstate), [Alarm](#alarm), [AlarmAdd](#alarmadd), [CalendarEventAdd](#calendareventadd), [CalendarEventGet](#calendareventget), [CalendarEventQuery](#calendareventquery), [CalendarPick](#calendarpick), [ContactPick](#contactpick), [ContactQuery](#contactquery), [ContentChanged](#contentchanged), [ContentDelete](#contentdelete), [ContentInsert](#contentinsert), [ContentOffer](#contentoffer), [ContentOfferResult](#contentofferresult), [ContentPick](#contentpick), [ContentProviderCall](#contentprovidercall), [ContentQuery](#contentquery), [ContentRead](#contentread), [ContentShared](#contentshared), [ContentUpdate](#contentupdate), [ContentView](#contentview), [ContentWrite](#contentwrite), [DatabaseModify](#databasemodify), [DatabaseQuery](#databasequery), [KeyChainAliasPick](#keychainaliaspick), [TimerAdd](#timeradd)
- **Camera & sound**: [AudioDeviceConnected](#audiodeviceconnected), [AudioDeviceRecording](#audiodevicerecording), [AudioPlayerControl](#audioplayercontrol), [AudioRecordStart](#audiorecordstart), [AudioRecordStop](#audiorecordstop), [AudioStreamMuted](#audiostreammuted), [AudioStreamSetMute](#audiostreamsetmute), [AudioVolume](#audiovolume), [AudioVolumeSet](#audiovolumeset), [BarcodeScan](#barcodescan), [BluetoothDeviceActiveSet](#bluetoothdeviceactiveset), [BluetoothScoSetState](#bluetoothscosetstate), [CameraAvailable](#cameraavailable), [CaptureImage](#captureimage), [CaptureVideo](#capturevideo), [FlashlightEnabled](#flashlightenabled), [FlashlightSetState](#flashlightsetstate), [HotwordDetected](#hotworddetected), [ImageCrop](#imagecrop), [ImageFlip](#imageflip), [ImageLoad](#imageload), [ImageRescale](#imagerescale), [ImageRotate](#imagerotate), [ImageSampleColor](#imagesamplecolor), [ImageUnload](#imageunload), [ImageWrite](#imagewrite), [MediaPlaying](#mediaplaying), [MediaStoreAdd](#mediastoreadd), [MediaStoreRemove](#mediastoreremove), [MediaTagsRead](#mediatagsread), [MicrophoneMuted](#microphonemuted), [MicrophoneSetMute](#microphonesetmute), [QrCodeGenerate](#qrcodegenerate), [RingtonePick](#ringtonepick), [Screenshot](#screenshot), [SoundLevel](#soundlevel), [SoundPlay](#soundplay), [SoundStop](#soundstop), [SpeakPlay](#speakplay), [SpeakStop](#speakstop), [SpeakToFile](#speaktofile), [SpeakerphoneOn](#speakerphoneon), [SpeakerphoneSetState](#speakerphonesetstate), [SpeechRecognition](#speechrecognition), [TakePicture](#takepicture), [TextRecognition](#textrecognition), [TonePlay](#toneplay), [ToneStop](#tonestop), [VibrateStart](#vibratestart), [VibrateStop](#vibratestop), [VideoRecordStart](#videorecordstart), [VideoRecordStop](#videorecordstop)
- **Location**: [Geocoding](#geocoding), [GeocodingReverse](#geocodingreverse), [LocationAt](#locationat), [LocationGet](#locationget), [LocationMock](#locationmock), [LocationPick](#locationpick), [LocationProviderEnabled](#locationproviderenabled), [LocationProviderSetState](#locationprovidersetstate), [LocationShow](#locationshow), [Weather](#weather)
- **Sensor**: [AmbientLight](#ambientlight), [AmbientTemperature](#ambienttemperature), [AtmosphericPressure](#atmosphericpressure), [DeviceAcceleration](#deviceacceleration), [DeviceOrientation](#deviceorientation), [HeartRate](#heartrate), [HingeAngle](#hingeangle), [MagneticFieldStrength](#magneticfieldstrength), [MotionGesture](#motiongesture), [Pedometer](#pedometer), [PhysicalActivity](#physicalactivity), [Proximity](#proximity), [RelativeHumidity](#relativehumidity), [SignificantDeviceMotion](#significantdevicemotion), [UserAsleep](#userasleep)
- **Battery & power**: [BatteryCharging](#batterycharging), [BatteryLevel](#batterylevel), [BatteryProperties](#batteryproperties), [CpuSpeedGet](#cpuspeedget), [CpuSpeedSet](#cpuspeedset), [DeviceIdleModeActive](#deviceidlemodeactive), [DeviceIdleModeSetState](#deviceidlemodesetstate), [DeviceInteractive](#deviceinteractive), [DeviceKeepAwake](#devicekeepawake), [DeviceReboot](#devicereboot), [DeviceRestart](#devicerestart), [DeviceShutdown](#deviceshutdown), [DisplayPowerMode](#displaypowermode), [DisplayPowerModeSet](#displaypowermodeset), [PowerSaveModeEnabled](#powersavemodeenabled), [PowerSaveModeSetState](#powersavemodesetstate), [PowerSourcePlugged](#powersourceplugged)
- **Settings**: [CyanogenModProfile](#cyanogenmodprofile), [CyanogenModProfileSet](#cyanogenmodprofileset), [InputMethodPick](#inputmethodpick), [InputMethodSet](#inputmethodset), [InterruptionFilter](#interruptionfilter), [InterruptionFilterSet](#interruptionfilterset), [NotificationPolicyGet](#notificationpolicyget), [NotificationPolicySet](#notificationpolicyset), [RingerMode](#ringermode), [RingerModeSet](#ringermodeset), [RingtoneGet](#ringtoneget), [RingtoneSet](#ringtoneset), [ScreenBrightness](#screenbrightness), [ScreenBrightnessSet](#screenbrightnessset), [ScreenOffTimeout](#screenofftimeout), [ScreenOffTimeoutSet](#screenofftimeoutset), [SystemLanguageGet](#systemlanguageget), [SystemLanguageSet](#systemlanguageset), [SystemPropertyGet](#systempropertyget), [SystemSettingGet](#systemsettingget), [SystemSettingSet](#systemsettingset), [WallpaperColorsGet](#wallpapercolorsget), [WallpaperImageSet](#wallpaperimageset), [WallpaperLiveSet](#wallpaperliveset)

## Flow

### FailureCatch

**Failure catch** — Catch failure in subsequent blocks.  
Group: Flow · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/failure_catch.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `onFailure` | ERROR — where execution continues when a following block fails | arrow: id/label of the next block |
| `retryLimit` | Retry limit | text, number or '=expr' |
| `varRetryCount` | Retry count | variable name (bare word) |
| `varFailureStatementId` | Failure block id | variable name (bare word) |
| `varFailureType` | Failure type | variable name (bare word) |
| `varFailureMessage` | Failure message | variable name (bare word) |

#### Template

```yaml
- id: failure_catch
  block: FailureCatch
  onComplete: <next block id>  # OK — next block after this action
  onFailure: <next block id>  # ERROR — where execution continues when a following block fails
  retryLimit:  # Retry limit — text, number or '=expr'
  varRetryCount:  # Retry count — variable name (bare word)
  varFailureStatementId:  # Failure block id — variable name (bare word)
  varFailureType:  # Failure type — variable name (bare word)
  varFailureMessage:  # Failure message — variable name (bare word)
```

### FiberStop

**Fiber stop** — Stop a running fiber.  
Group: Flow · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/fiber_stop.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `fiberUri` | Fiber URI | text, number or '=expr' |

#### Template

```yaml
- id: fiber_stop
  block: FiberStop
  onComplete: <next block id>  # OK — next block after this action
  fiberUri:  # Fiber URI — text, number or '=expr'
```

### FiberStopped

**Fiber stopped?** — Check if a fiber has stopped.  
Group: Flow · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/fiber_stopped.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When stopped; app default `1` |
| `fiberUri` | Fiber URI | text, number or '=expr' |

#### Template

```yaml
- id: fiber_stopped
  block: FiberStopped
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When stopped
  fiberUri:  # Fiber URI — text, number or '=expr'
```

### FlowBeginning

**Flow beginning** — The starting point of a flow.  
Group: Flow · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/flow_beginning.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `title` | Title | text |
| `hidden` | Hidden | true/false |
| `parallel` | Parallel launch | true/false |
| `varPayload` | Payload | variable name (bare word) |
| `varFiberUri` | Fiber URI (deprecated) | variable name (bare word) |

#### Template

```yaml
- id: flow_beginning
  block: FlowBeginning
  onComplete: <next block id>  # OK — next block after this action
  title:  # Title — text
  hidden:  # Hidden — true/false
  parallel:  # Parallel launch — true/false
  varPayload:  # Payload — variable name (bare word)
  varFiberUri:  # Fiber URI (deprecated) — variable name (bare word)
```

### FlowBeginningPick

**Flow beginning pick?** — Let user pick a flow beginning.  
Group: Flow · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/flow_beginning_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `varFlowUri` | Picked flow URI | variable name (bare word) — output (output) |
| `varFlowTitle` | Picked flow title | variable name (bare word) — output (output) |
| `varFlowDescription` | Picked flow description | variable name (bare word) — output (output) |
| `varBeginningTitle` | Picked beginning title | variable name (bare word) — output (output) |

#### Template

```yaml
- id: flow_beginning_pick
  block: FlowBeginningPick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  varFlowUri:  # Picked flow URI — variable name (bare word) — output
  varFlowTitle:  # Picked flow title — variable name (bare word) — output
  varFlowDescription:  # Picked flow description — variable name (bare word) — output
  varBeginningTitle:  # Picked beginning title — variable name (bare word) — output
```

### FlowPick

**Flow pick?** — Let user pick a flow.  
Group: Flow · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/flow_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `varFlowUri` | Picked flow URI | variable name (bare word) — output (output) |
| `varFlowTitle` | Picked flow title | variable name (bare word) — output (output) |
| `varFlowDescription` | Picked flow description | variable name (bare word) — output (output) |

#### Template

```yaml
- id: flow_pick
  block: FlowPick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  varFlowUri:  # Picked flow URI — variable name (bare word) — output
  varFlowTitle:  # Picked flow title — variable name (bare word) — output
  varFlowDescription:  # Picked flow description — variable name (bare word) — output
```

### FlowStart

**Flow start** — Start another flow.  
Group: Flow · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/flow_start.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `stopWithParent` | Stop with parent | true/false |
| `flowUri` | Flow URI | text, number or '=expr' |
| `payload` | Payload | text, number or '=expr' |
| `varChildFiberUri` | Fiber URI | variable name (bare word) |

#### Template

```yaml
- id: flow_start
  block: FlowStart
  onComplete: <next block id>  # OK — next block after this action
  stopWithParent:  # Stop with parent — true/false
  flowUri:  # Flow URI — text, number or '=expr'
  payload:  # Payload — text, number or '=expr'
  varChildFiberUri:  # Fiber URI — variable name (bare word)
```

### FlowStop

**Flow stop** — Stop a flow and all its running fibers.  
Group: Flow · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/flow_stop.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `flowUri` | Flow URI | text, number or '=expr' |

#### Template

```yaml
- id: flow_stop
  block: FlowStop
  onComplete: <next block id>  # OK — next block after this action
  flowUri:  # Flow URI — text, number or '=expr'
```

### Fork

**Fork** — Clone the running fiber from this point.  
Group: Flow · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/fork.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `onChildFiber` | NEW — where the newly forked (child) fiber continues | arrow: id/label of the next block |
| `stopWithParent` | Stop with parent | true/false |
| `varChildFiberUri` | Child fiber URI | variable name (bare word) |
| `varParentFiberUri` | Parent fiber URI | variable name (bare word) |

#### Template

```yaml
- id: fork
  block: Fork
  onComplete: <next block id>  # OK — next block after this action
  onChildFiber: <next block id>  # NEW — where the newly forked (child) fiber continues
  stopWithParent:  # Stop with parent — true/false
  varChildFiberUri:  # Child fiber URI — variable name (bare word)
  varParentFiberUri:  # Parent fiber URI — variable name (bare word)
```

### Goto

**Go to** — Transfer control to a Label block.  
Group: Flow · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/goto.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `labels` | list of Label blocks this Go to may jump to | list of block ids/labels |
| `labelValue` | Label value | text, number or '=expr' |

#### Template

```yaml
- id: goto
  block: Goto
  onComplete: <next block id>  # OK — next block after this action
  labels:  #  — list of block ids/labels
  labelValue:  # Label value — text, number or '=expr'
```

### Label

**Label** — A destination for Go to blocks.  
Group: Flow · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/label.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `value` | Label value | text, number or '=expr' |

#### Template

```yaml
- id: label
  block: Label
  onComplete: <next block id>  # OK — next block after this action
  value:  # Label value — text, number or '=expr'
```

### LogAppend

**Log append** — Append a message to the flow log file.  
Group: Flow · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/log_append.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `message` | Message | text, number or '=expr' |
| `whenLogging` | Logging | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: log_append
  block: LogAppend
  onComplete: <next block id>  # OK — next block after this action
  message:  # Message — text, number or '=expr'
  whenLogging:  # Logging — true/false (stored as 1/0) or '=expr'
```

### Subroutine

**Subroutine** — Execute a subroutine.  
Group: Flow · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/subroutine.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `onChildFiber` | NEW — where the newly forked (child) fiber continues | arrow: id/label of the next block |
| `returnVariables` |  | list of variable names |

#### Template

```yaml
- id: subroutine
  block: Subroutine
  onComplete: <next block id>  # OK — next block after this action
  onChildFiber: <next block id>  # NEW — where the newly forked (child) fiber continues
  returnVariables:  #  — list of variable names
```

## General

### AndroidVersion

**Android version?** — Check Android version.  
Group: General · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/android_version.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `minLevel` | Minimum version | one of: `14` 4.0, 4.0.1, 4.0.2 (Ice Cream Sandwich), `15` 4.0.3, 4.0.4 (Ice Cream Sandwich MR1), `16` 4.1, 4.1.1 (Jelly Bean), `17` 4.2, 4.2.2 (Jelly Bean MR1), `18` 4.3 (Jelly Bean MR2), `19` 4.4 (KitKat), `21` 5.0 (Lollipop), `22` 5.1 (Lollipop MR1), `23` 6.0 (Marshmallow), `24` 7.0 (Nougat), `25` 7.1 (Nougat MR1), `26` 8.0 (Oreo), `27` 8.1 (Oreo MR1), `28` 9.0 (Pie), `29` 10.0 (Q), `30` 11.0 (R), `31` 12.0 (S), `32` 12.1 (S V2), `33` 13.0 (Tiramisu), `34` 14.0 (Upside Down Cake), `35` 15.0 (Vanilla Ice Cream), `36` 16.0 (Baklava) |
| `maxLevel` | Maximum version | one of: `14` 4.0, 4.0.1, 4.0.2 (Ice Cream Sandwich), `15` 4.0.3, 4.0.4 (Ice Cream Sandwich MR1), `16` 4.1, 4.1.1 (Jelly Bean), `17` 4.2, 4.2.2 (Jelly Bean MR1), `18` 4.3 (Jelly Bean MR2), `19` 4.4 (KitKat), `21` 5.0 (Lollipop), `22` 5.1 (Lollipop MR1), `23` 6.0 (Marshmallow), `24` 7.0 (Nougat), `25` 7.1 (Nougat MR1), `26` 8.0 (Oreo), `27` 8.1 (Oreo MR1), `28` 9.0 (Pie), `29` 10.0 (Q), `30` 11.0 (R), `31` 12.0 (S), `32` 12.1 (S V2), `33` 13.0 (Tiramisu), `34` 14.0 (Upside Down Cake), `35` 15.0 (Vanilla Ice Cream), `36` 16.0 (Baklava) |
| `varLevel` | Current version | variable name (bare word) — output (output) |

#### Template

```yaml
- id: android_version
  block: AndroidVersion
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  minLevel:  # Minimum version — 14=4.0, 4.0.1, 4.0.2 (Ice Cream Sandwich), 15=4.0.3, 4.0.4 (Ice Cream Sandwich MR1), 16=4.1, 4.1.1 (Jelly Bean), 17=4.2, 4.2.2 (Jelly Bean MR1), 18=4.3 (Jelly Bean MR2), 19=4.4 (KitKat), …
  maxLevel:  # Maximum version — 14=4.0, 4.0.1, 4.0.2 (Ice Cream Sandwich), 15=4.0.3, 4.0.4 (Ice Cream Sandwich MR1), 16=4.1, 4.1.1 (Jelly Bean), 17=4.2, 4.2.2 (Jelly Bean MR1), 18=4.3 (Jelly Bean MR2), 19=4.4 (KitKat), …
  varLevel:  # Current version — variable name (bare word) — output
```

### ArrayAdd

**Array add** — Insert or append a value to an array.  
Group: General · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/array_add.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `index` | Index | text, number or '=expr' |
| `varArray` | Array | variable name (bare word) |
| `value` | Value | text, number or '=expr' |

#### Template

```yaml
- id: array_add
  block: ArrayAdd
  onComplete: <next block id>  # OK — next block after this action
  index:  # Index — text, number or '=expr'
  varArray:  # Array — variable name (bare word)
  value:  # Value — text, number or '=expr'
```

### ArrayRemove

**Array remove** — Remove a value from an array.  
Group: General · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/array_remove.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `index` | Index | text, number or '=expr' |
| `varArray` | Array | variable name (bare word) |
| `varOldValue` | Value removed | variable name (bare word) — output (output) |

#### Template

```yaml
- id: array_remove
  block: ArrayRemove
  onComplete: <next block id>  # OK — next block after this action
  index:  # Index — text, number or '=expr'
  varArray:  # Array — variable name (bare word)
  varOldValue:  # Value removed — variable name (bare word) — output
```

### ArraySet

**Array set** — Replace a value in an array.  
Group: General · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/array_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `index` | Index | text, number or '=expr' |
| `varArray` | Array | variable name (bare word) |
| `value` | Value | text, number or '=expr' |

#### Template

```yaml
- id: array_set
  block: ArraySet
  onComplete: <next block id>  # OK — next block after this action
  index:  # Index — text, number or '=expr'
  varArray:  # Array — variable name (bare word)
  value:  # Value — text, number or '=expr'
```

### DestructuringAssign

**Destructuring assign** — Assign multiple variables from array elements.  
Group: General · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/destructuring_assign.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `value` | Value | text, number or '=expr' |
| `variables` |  | list of variable names |

#### Template

```yaml
- id: destructuring_assign
  block: DestructuringAssign
  onComplete: <next block id>  # OK — next block after this action
  value:  # Value — text, number or '=expr'
  variables:  #  — list of variable names
```

### DictionaryPut

**Dictionary put** — Associate a value with the specified key in a dictionary.  
Group: General · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/dictionary_put.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `key` | Key | text, number or '=expr' |
| `varDictionary` | Dictionary | variable name (bare word) |
| `varOldValue` | Value replaced | variable name (bare word) — output (output) |
| `value` | Value | text, number or '=expr' |
| `type` | Conversion type | one of: `Boolean` Boolean, `BooleanArray` BooleanArray, `Bundle` Bundle, `BundleArray` BundleArray, `BundleList` BundleList, `Byte` Byte, `ByteArray` ByteArray, `Char` Char, `CharArray` CharArray, `CharSequence` CharSequence, `CharSequenceArray` CharSequenceArray, `CharSequenceList` CharSequenceList, `Double` Double, `DoubleArray` DoubleArray, `Float` Float, `FloatArray` FloatArray, `Int` Int, `IntArray` IntArray, `IntList` IntList, `Long` Long, `LongArray` LongArray, `Short` Short, `ShortArray` ShortArray, `String` String, `StringArray` StringArray, `StringList` StringList, `Uri` Uri, `UriArray` UriArray, `UriList` UriList, `ComponentName` ComponentName, `ComponentNameArray` ComponentNameArray, `ComponentNameList` ComponentNameList, `Intent` Intent, `IntentArray` IntentArray, `IntentList` IntentList, `Rect` Rect, `Uuid` Uuid |

#### Template

```yaml
- id: dictionary_put
  block: DictionaryPut
  onComplete: <next block id>  # OK — next block after this action
  key:  # Key — text, number or '=expr'
  varDictionary:  # Dictionary — variable name (bare word)
  varOldValue:  # Value replaced — variable name (bare word) — output
  value:  # Value — text, number or '=expr'
  type:  # Conversion type — Boolean=Boolean, BooleanArray=BooleanArray, Bundle=Bundle, BundleArray=BundleArray, BundleList=BundleList, Byte=Byte, …
```

### DictionaryRemove

**Dictionary remove** — Remove the mapping for a key from a dictionary.  
Group: General · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/dictionary_remove.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `key` | Key | text, number or '=expr' |
| `varDictionary` | Dictionary | variable name (bare word) |
| `varOldValue` | Value removed | variable name (bare word) — output (output) |

#### Template

```yaml
- id: dictionary_remove
  block: DictionaryRemove
  onComplete: <next block id>  # OK — next block after this action
  key:  # Key — text, number or '=expr'
  varDictionary:  # Dictionary — variable name (bare word)
  varOldValue:  # Value removed — variable name (bare word) — output
```

### ExpressionDecision

**Expression true?** — Check if an expression result is true.  
Group: General · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/expression_decision.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `expression` | Formula | text, number or '=expr' |

#### Template

```yaml
- id: expression_decision
  block: ExpressionDecision
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  expression:  # Formula — text, number or '=expr'
```

### ForEach

**For each** — Iterate over each element in an array, entry in a dictionary or a number of times.  
Group: General · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/for_each.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `onEachElement` | EACH — loop body, run once per element; return to this block to continue | arrow: id/label of the next block |
| `container` | Container | text, number or '=expr' |
| `until` | Until | text, number or '=expr' |
| `varEntryValue` | Entry value | variable name (bare word) — output (output) |
| `varEntryIndex` | Entry index | variable name (bare word) — output (output) |
| `varEntryKey` | Dictionary key | variable name (bare word) — output (output) |

#### Template

```yaml
- id: for_each
  block: ForEach
  onComplete: <next block id>  # OK — next block after this action
  onEachElement: <next block id>  # EACH — loop body, run once per element; return to this block to continue
  container:  # Container — text, number or '=expr'
  until:  # Until — text, number or '=expr'
  varEntryValue:  # Entry value — variable name (bare word) — output
  varEntryIndex:  # Entry index — variable name (bare word) — output
  varEntryKey:  # Dictionary key — variable name (bare word) — output
```

### VariableAssign

**Variable set** — Assign a value to a variable.  
Group: General · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/variable_assign.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `value` | Value | text, number or '=expr' |
| `variable` | Variable | variable name (bare word) |

#### Template

```yaml
- id: variable_assign
  block: VariableAssign
  onComplete: <next block id>  # OK — next block after this action
  value:  # Value — text, number or '=expr'
  variable:  # Variable — variable name (bare word)
```

## Concurrency

### AtomicAdd

**Atomic add & load** — Adds the delta to the stored value and assign the sum to the variable.  
Group: Concurrency · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/atomic_add.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `varAtomic` | Atomic variable | variable name (bare word) |
| `delta` | Delta value | text, number or '=expr' |

#### Template

```yaml
- id: atomic_add
  block: AtomicAdd
  onComplete: <next block id>  # OK — next block after this action
  varAtomic:  # Atomic variable — variable name (bare word)
  delta:  # Delta value — text, number or '=expr'
```

### AtomicClearAll

**Atomic clear all** — Clear all stored values.  
Group: Concurrency · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/atomic_clear_all.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |

#### Template

```yaml
- id: atomic_clear_all
  block: AtomicClearAll
  onComplete: <next block id>  # OK — next block after this action
```

### AtomicCompareAndStore

**Atomic compare & store?** — Compare the stored value and replace it with the variable value.  
Group: Concurrency · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/atomic_cas.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `varAtomic` | Atomic variable | variable name (bare word) |
| `expect` | Expected value | text, number or '=expr' |

#### Template

```yaml
- id: atomic_compare_and_store
  block: AtomicCompareAndStore
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  varAtomic:  # Atomic variable — variable name (bare word)
  expect:  # Expected value — text, number or '=expr'
```

### AtomicLoad

**Atomic load** — Assign the stored value to the variable.  
Group: Concurrency · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/atomic_load.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `varAtomic` | Atomic variable | variable name (bare word) |

#### Template

```yaml
- id: atomic_load
  block: AtomicLoad
  onComplete: <next block id>  # OK — next block after this action
  varAtomic:  # Atomic variable — variable name (bare word)
```

### AtomicStore

**Atomic store** — Store the current variable value.  
Group: Concurrency · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/atomic_store.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `varAtomic` | Atomic variable | variable name (bare word) |

#### Template

```yaml
- id: atomic_store
  block: AtomicStore
  onComplete: <next block id>  # OK — next block after this action
  varAtomic:  # Atomic variable — variable name (bare word)
```

### VariablesGive

**Variables give** — Give variable values to a taker in another fiber.  
Group: Concurrency · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/variables_give.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `taker` | Taker block | arrow: id/label of the next block |
| `takerFiberUri` | Taker fiber URI | text, number or '=expr' |

#### Template

```yaml
- id: variables_give
  block: VariablesGive
  onComplete: <next block id>  # OK — next block after this action
  taker: <next block id>  # the Variables take block that receives the variables
  takerFiberUri:  # Taker fiber URI — text, number or '=expr'
```

### VariablesTake

**Variables take?** — Take variable values given from other fibers.  
Group: Concurrency · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/variables_take.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When available; app default `1` |
| `varGiverFiberUri` | Giver fiber URI | variable name (bare word) — output (output) |
| `variables` |  | list of variable names |

#### Template

```yaml
- id: variables_take
  block: VariablesTake
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When available
  varGiverFiberUri:  # Giver fiber URI — variable name (bare word) — output
  variables:  #  — list of variable names
```

## Date & time

### DatePick

**Date pick?** — Let user pick a date.  
Group: Date & time · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/date_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `title` | Title | text, number or '=expr' |
| `style` | Style | one of: `0` Keypad, `1` Calendar |
| `initialTimestamp` | Initial date | time in seconds since epoch ('=Now', '=date(...)')  |
| `varTimestamp` | Picked date (timestamp) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: date_pick
  block: DatePick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  title:  # Title — text, number or '=expr'
  style:  # Style — 0=Keypad, 1=Calendar
  initialTimestamp:  # Initial date — time in seconds since epoch ('=Now', '=date(...)') 
  varTimestamp:  # Picked date (timestamp) — variable name (bare word) — output
```

### Delay

**Delay** — Wait for an amount of time.  
Group: Date & time · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/delay.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `1` Exact, `0` Inexact; app default `1` |
| `wakeup` | Wake up | true/false (stored as 1/0) or '=expr' |
| `duration` | Duration | number of seconds or '=expr' |

#### Template

```yaml
- id: delay
  block: Delay
  onComplete: <next block id>  # OK — next block after this action
  continuity: 1  # Proceed — 1=Exact, 0=Inexact
  wakeup:  # Wake up — true/false (stored as 1/0) or '=expr'
  duration:  # Duration — number of seconds or '=expr'
```

### DurationPick

**Duration pick?** — Let user pick a duration.  
Group: Date & time · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/duration_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `title` | Title | text, number or '=expr' |
| `signed` | Signed | true/false (stored as 1/0) or '=expr' |
| `showSeconds` | Seconds precision | true/false (stored as 1/0) or '=expr' |
| `initialDuration` | Initial duration | number of seconds or '=expr' |
| `varDuration` | Duration in seconds | variable name (bare word) — output (output) |

#### Template

```yaml
- id: duration_pick
  block: DurationPick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  title:  # Title — text, number or '=expr'
  signed:  # Signed — true/false (stored as 1/0) or '=expr'
  showSeconds:  # Seconds precision — true/false (stored as 1/0) or '=expr'
  initialDuration:  # Initial duration — number of seconds or '=expr'
  varDuration:  # Duration in seconds — variable name (bare word) — output
```

### TimeAwait

**Time await** — Await a specific or recurring time.  
Group: Date & time · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/time_await.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `2` Exact, `1` Inexact; app default `2` |
| `wakeup` | Wake up | true/false (stored as 1/0) or '=expr'; app default `true` |
| `timeZone` | Time zone | one of the choices (value or title) or '=expr' |
| `timeOfDay` | Time of day | seconds since midnight or '=expr' |
| `weekdays` | Weekdays | one of: `0x1` Sunday, `0x2` Monday, `0x4` Tuesday, `0x8` Wednesday, `0x10` Thursday, `0x20` Friday, `0x40` Saturday |
| `dayOfMonth` | Day of month | text, number or '=expr' |
| `months` | Months | one of: `0x1` January, `0x2` February, `0x4` March, `0x8` April, `0x10` May, `0x20` June, `0x40` July, `0x80` August, `0x100` September, `0x200` October, `0x400` November, `0x800` December |
| `year` | Year | text, number or '=expr' |

#### Template

```yaml
- id: time_await
  block: TimeAwait
  onComplete: <next block id>  # OK — next block after this action
  continuity: 2  # Proceed — 2=Exact, 1=Inexact
  wakeup: true  # Wake up — true/false (stored as 1/0) or '=expr'
  timeZone:  # Time zone — one of the choices (value or title) or '=expr'
  timeOfDay:  # Time of day — seconds since midnight or '=expr'
  weekdays:  # Weekdays — 0x1=Sunday, 0x2=Monday, 0x4=Tuesday, 0x8=Wednesday, 0x10=Thursday, 0x20=Friday, …
  dayOfMonth:  # Day of month — text, number or '=expr'
  months:  # Months — 0x1=January, 0x2=February, 0x4=March, 0x8=April, 0x10=May, 0x20=June, …
  year:  # Year — text, number or '=expr'
```

### TimePick

**Time pick?** — Let user pick a time of day.  
Group: Date & time · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/time_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `title` | Title | text, number or '=expr' |
| `style` | Style | one of: `0` Keypad, `1` Radial |
| `initialTimeOfDay` | Initial time of day | seconds since midnight or '=expr' |
| `varTimeOfDay` | Picked time of day (seconds since midnight) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: time_pick
  block: TimePick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  title:  # Title — text, number or '=expr'
  style:  # Style — 0=Keypad, 1=Radial
  initialTimeOfDay:  # Initial time of day — seconds since midnight or '=expr'
  varTimeOfDay:  # Picked time of day (seconds since midnight) — variable name (bare word) — output
```

### TimeWindow

**Time window?** — Check or await a specific or recurring window of time.  
Group: Date & time · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/time_window.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `2` Exact, `1` Inexact; app default `2` |
| `wakeup` | Wake up | true/false (stored as 1/0) or '=expr'; app default `true` |
| `timestamp` | Timestamp | time in seconds since epoch ('=Now', '=date(...)')  |
| `timeZone` | Time zone | one of the choices (value or title) or '=expr' |
| `timeOfDay` | Time of day | seconds since midnight or '=expr' |
| `duration` | Duration | number of seconds or '=expr' |
| `weekdays` | Weekdays | one of: `0x1` Sunday, `0x2` Monday, `0x4` Tuesday, `0x8` Wednesday, `0x10` Thursday, `0x20` Friday, `0x40` Saturday |
| `dayOfMonth` | Day of month | text, number or '=expr' |
| `months` | Months | one of: `0x1` January, `0x2` February, `0x4` March, `0x8` April, `0x10` May, `0x20` June, `0x40` July, `0x80` August, `0x100` September, `0x200` October, `0x400` November, `0x800` December |
| `year` | Year | text, number or '=expr' |

#### Template

```yaml
- id: time_window
  block: TimeWindow
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 2  # Proceed — 0=Immediately, 2=Exact, 1=Inexact
  wakeup: true  # Wake up — true/false (stored as 1/0) or '=expr'
  timestamp:  # Timestamp — time in seconds since epoch ('=Now', '=date(...)') 
  timeZone:  # Time zone — one of the choices (value or title) or '=expr'
  timeOfDay:  # Time of day — seconds since midnight or '=expr'
  duration:  # Duration — number of seconds or '=expr'
  weekdays:  # Weekdays — 0x1=Sunday, 0x2=Monday, 0x4=Tuesday, 0x8=Wednesday, 0x10=Thursday, 0x20=Friday, …
  dayOfMonth:  # Day of month — text, number or '=expr'
  months:  # Months — 0x1=January, 0x2=February, 0x4=March, 0x8=April, 0x10=May, 0x20=June, …
  year:  # Year — text, number or '=expr'
```

### TimeZoneGet

**Time zone get** — Get the current time zone.  
Group: Date & time · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/time_zone_get.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `varTimezoneId` | Current time zone ID | variable name (bare word) |
| `varTimezoneOffset` | Current time zone offset (seconds) | variable name (bare word) |

#### Template

```yaml
- id: time_zone_get
  block: TimeZoneGet
  onComplete: <next block id>  # OK — next block after this action
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  varTimezoneId:  # Current time zone ID — variable name (bare word)
  varTimezoneOffset:  # Current time zone offset (seconds) — variable name (bare word)
```

### TimeZoneSet

**Time zone set** — Set the current time zone.  
Group: Date & time · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/time_zone_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `timeZone` | Time zone | one of the choices (value or title) or '=expr' |

#### Template

```yaml
- id: time_zone_set
  block: TimeZoneSet
  onComplete: <next block id>  # OK — next block after this action
  timeZone:  # Time zone — one of the choices (value or title) or '=expr'
```

## Interface

### AccessibilityButton

**Accessibility button** — Await accessibility button click.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/accessibility_button.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `displayId` | Display id (Android 11+) | text, number or '=expr' |

#### Template

```yaml
- id: accessibility_button
  block: AccessibilityButton
  onComplete: <next block id>  # OK — next block after this action
  displayId:  # Display id (Android 11+) — text, number or '=expr'
```

### AppWidgetConfigure

**Widget configure** — User has started adding a home or lock screen widget interface.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/appwidget_configure.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `title` | Title | text, number or '=expr' |
| `hostCategories` | Host categories (Android 4.2+) | one of: `0x1` Home screen, `0x2` Keyguard, `0x4` Search box (Android 5+) |
| `varInterfaceUri` | Interface URI | variable name (bare word) — output (output) |
| `varHostCategory` | Host category (Android 4.2+) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: app_widget_configure
  block: AppWidgetConfigure
  onComplete: <next block id>  # OK — next block after this action
  title:  # Title — text, number or '=expr'
  hostCategories:  # Host categories (Android 4.2+) — 0x1=Home screen, 0x2=Keyguard, 0x4=Search box (Android 5+)
  varInterfaceUri:  # Interface URI — variable name (bare word) — output
  varHostCategory:  # Host category (Android 4.2+) — variable name (bare word) — output
```

### AssistRequest

**Assist request** — Await a user assist request.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/assist_request.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `title` | Title | text, number or '=expr' |
| `visibility` | Visibility | one of: `-1` Secret, `0` Private, `1` Public |
| `varPackageName` | Context package | variable name (bare word) — output (output) |
| `varActivityClassName` | Context activity class | variable name (bare word) — output (output) |
| `varIntentAction` | Context action | variable name (bare word) — output (output) |
| `varIntentCategories` | Array of context categories | variable name (bare word) — output (output) |
| `varIntentUri` | Context data URI | variable name (bare word) — output (output) |
| `varIntentMimeType` | Context MIME type | variable name (bare word) — output (output) |
| `varIntentExtras` | Dictionary with context extras | variable name (bare word) — output (output) |
| `varWebUri` | Context web URL | variable name (bare word) — output (output) |

#### Template

```yaml
- id: assist_request
  block: AssistRequest
  onComplete: <next block id>  # OK — next block after this action
  title:  # Title — text, number or '=expr'
  visibility:  # Visibility — -1=Secret, 0=Private, 1=Public
  varPackageName:  # Context package — variable name (bare word) — output
  varActivityClassName:  # Context activity class — variable name (bare word) — output
  varIntentAction:  # Context action — variable name (bare word) — output
  varIntentCategories:  # Array of context categories — variable name (bare word) — output
  varIntentUri:  # Context data URI — variable name (bare word) — output
  varIntentMimeType:  # Context MIME type — variable name (bare word) — output
  varIntentExtras:  # Dictionary with context extras — variable name (bare word) — output
  varWebUri:  # Context web URL — variable name (bare word) — output
```

### AttentionLight

**Attention light** — Turn the attention LED light on or off.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/attention_light.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Attention light | one of: `1` On, `0` Off; app default `0` |
| `color` | Light color | ARGB color number, e.g. 0xFF00FF00 as '=0xFF00FF00' |

#### Template

```yaml
- id: attention_light
  block: AttentionLight
  onComplete: <next block id>  # OK — next block after this action
  state: 0  # Attention light — 1=On, 0=Off
  color:  # Light color — ARGB color number, e.g. 0xFF00FF00 as '=0xFF00FF00'
```

### CarModeEnabled

**Car mode enabled?** — Check if car UI mode is enabled.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/car_mode_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |

#### Template

```yaml
- id: car_mode_enabled
  block: CarModeEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
```

### CarModeSetState

**Car mode set state** — Enable or disable car UI mode.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/car_mode_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Car mode | one of: `0` Off, `1` On, `2` On, allow device sleep (Android 5+) |
| `goHome` | Go home | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: car_mode_set_state
  block: CarModeSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # Car mode — 0=Off, 1=On, 2=On, allow device sleep (Android 5+)
  goHome:  # Go home — true/false (stored as 1/0) or '=expr'
```

### ClipboardGet

**Clipboard get** — Get clipboard content as text.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/clipboard_get.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `varContent` | Text content | variable name (bare word) — output (output) |

#### Template

```yaml
- id: clipboard_get
  block: ClipboardGet
  onComplete: <next block id>  # OK — next block after this action
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  varContent:  # Text content — variable name (bare word) — output
```

### ClipboardSet

**Clipboard set** — Set clipboard content.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/clipboard_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `text` | Content text | text, number or '=expr' |
| `htmlText` | Content HTML (Android 4.1+) | text, number or '=expr' |
| `uri` | Content URI | text, number or '=expr' |
| `mimeType` | Content MIME type | text, number or '=expr' |
| `label` | Label | text, number or '=expr' |
| `sensitive` | Sensitive (Android 13+) | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: clipboard_set
  block: ClipboardSet
  onComplete: <next block id>  # OK — next block after this action
  text:  # Content text — text, number or '=expr'
  htmlText:  # Content HTML (Android 4.1+) — text, number or '=expr'
  uri:  # Content URI — text, number or '=expr'
  mimeType:  # Content MIME type — text, number or '=expr'
  label:  # Label — text, number or '=expr'
  sensitive:  # Sensitive (Android 13+) — true/false (stored as 1/0) or '=expr'
```

### ColorPick

**Color pick?** — Let user pick a color.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/color_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `initialColor` | Initial color | ARGB color number, e.g. 0xFF00FF00 as '=0xFF00FF00' |
| `hideOpacity` | Opacity | true/false (stored as 1/0) or '=expr' |
| `varColor` | Picked color | variable name (bare word) — output (output) |

#### Template

```yaml
- id: color_pick
  block: ColorPick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  initialColor:  # Initial color — ARGB color number, e.g. 0xFF00FF00 as '=0xFF00FF00'
  hideOpacity:  # Opacity — true/false (stored as 1/0) or '=expr'
  varColor:  # Picked color — variable name (bare word) — output
```

### DeviceDocked

**Device docked?** — Check if device is docked.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/device_docked.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `modes` | Docked to | one of: `4` Car dock, `2` Desk dock, `16` Digital desk dock, `8` Analog desk dock |

#### Template

```yaml
- id: device_docked
  block: DeviceDocked
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  modes:  # Docked to — 4=Car dock, 2=Desk dock, 16=Digital desk dock, 8=Analog desk dock
```

### DeviceLock

**Device lock** — Make the device lock, as if the screen lock timeout had expired.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/device_lock.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |

#### Template

```yaml
- id: device_lock
  block: DeviceLock
  onComplete: <next block id>  # OK — next block after this action
```

### DeviceSecure

**Device secure?** — Check if the device has configured a secure lock screen.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/device_secure.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `ignoreSimLock` | SIM lock (Android 6+) | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: device_secure
  block: DeviceSecure
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  ignoreSimLock:  # SIM lock (Android 6+) — true/false (stored as 1/0) or '=expr'
```

### DeviceUnlocked

**Device unlocked?** — Check if device is locked.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/device_unlocked.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |

#### Template

```yaml
- id: device_unlocked
  block: DeviceUnlocked
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
```

### DialogChoice

**Dialog choice?** — Show a dialog with a list of choices and await user decision.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/dialog_choice.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `title` | Title | text, number or '=expr' |
| `choiceTitles` | Choice titles | text, number or '=expr' |
| `choiceDescriptions` | Choice descriptions | text, number or '=expr' |
| `multiselect` | Multi-select | true/false (stored as 1/0) or '=expr' |
| `noselect` | No selection | true/false (stored as 1/0) or '=expr' |
| `preselected` | Pre-selected | text, number or '=expr' |
| `sort` | Sort | true/false (stored as 1/0) or '=expr' |
| `varSelectedIndices` | Array of selected indices/keys | variable name (bare word) — output (output) |

#### Template

```yaml
- id: dialog_choice
  block: DialogChoice
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  title:  # Title — text, number or '=expr'
  choiceTitles:  # Choice titles — text, number or '=expr'
  choiceDescriptions:  # Choice descriptions — text, number or '=expr'
  multiselect:  # Multi-select — true/false (stored as 1/0) or '=expr'
  noselect:  # No selection — true/false (stored as 1/0) or '=expr'
  preselected:  # Pre-selected — text, number or '=expr'
  sort:  # Sort — true/false (stored as 1/0) or '=expr'
  varSelectedIndices:  # Array of selected indices/keys — variable name (bare word) — output
```

### DialogConfirm

**Dialog confirm?** — Show a confirmation dialog and await user decision.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/dialog_confirm.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `title` | Title | text, number or '=expr' |
| `message` | Message | text, number or '=expr' |
| `linkify` | Linkify | one of: `0x1` Web URLs, `0x2` E-mail addresses, `0x4` Phone numbers |
| `positive` | Yes button | text, number or '=expr' |
| `negative` | No button | text, number or '=expr' |

#### Template

```yaml
- id: dialog_confirm
  block: DialogConfirm
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  title:  # Title — text, number or '=expr'
  message:  # Message — text, number or '=expr'
  linkify:  # Linkify — 0x1=Web URLs, 0x2=E-mail addresses, 0x4=Phone numbers
  positive:  # Yes button — text, number or '=expr'
  negative:  # No button — text, number or '=expr'
```

### DialogInput

**Dialog input?** — Show a text input dialog and await user decision.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/dialog_input.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `title` | Title | text, number or '=expr' |
| `inputType` | Input type | one of: `0x1` Text, `0x20001` Multiline text, `0x1001` Capitalized text, `0x21001` Capitalized multiline text, `0x2001` Capitalized words text, `0x22001` Capitalized words multiline text, `0x4001` Capitalized sentences text, `0x24001` Capitalized sentences multiline text, `0x2` Number, `0x1002` Signed number, `0x2002` Decimal number, `0x3002` Signed decimal number, `0x11` URI, `0x21` E-mail address, `0x81` Password, `0x91` Visible password, `0x12` PIN, `0x3` Phone number, `0xc1` Phonetic, `0x61` Person name, `0x71` Postal address, `0x4` Date and time, `0x14` Date only, `0x24` Time only |
| `regex` | Regular expression | text, number or '=expr' |
| `hint` | Hint | text, number or '=expr' |
| `prepopulate` | Pre-populate | text, number or '=expr' |
| `suggestions` | Suggestions | text, number or '=expr' |
| `varResultText` | Text entered | variable name (bare word) — output (output) |

#### Template

```yaml
- id: dialog_input
  block: DialogInput
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  title:  # Title — text, number or '=expr'
  inputType:  # Input type — 0x1=Text, 0x20001=Multiline text, 0x1001=Capitalized text, 0x21001=Capitalized multiline text, 0x2001=Capitalized words text, 0x22001=Capitalized words multiline text, …
  regex:  # Regular expression — text, number or '=expr'
  hint:  # Hint — text, number or '=expr'
  prepopulate:  # Pre-populate — text, number or '=expr'
  suggestions:  # Suggestions — text, number or '=expr'
  varResultText:  # Text entered — variable name (bare word) — output
```

### DialogMessage

**Dialog message** — Show a message dialog.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/dialog_message.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `title` | Title | text, number or '=expr' |
| `message` | Message | text, number or '=expr' |
| `linkify` | Linkify | one of: `0x1` Web URLs, `0x2` E-mail addresses, `0x4` Phone numbers |
| `dismiss` | Dismiss button | text, number or '=expr' |

#### Template

```yaml
- id: dialog_message
  block: DialogMessage
  onComplete: <next block id>  # OK — next block after this action
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  title:  # Title — text, number or '=expr'
  message:  # Message — text, number or '=expr'
  linkify:  # Linkify — 0x1=Web URLs, 0x2=E-mail addresses, 0x4=Phone numbers
  dismiss:  # Dismiss button — text, number or '=expr'
```

### DialogNumber

**Dialog number?** — Show a number selection dialog and await user decision.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/dialog_number.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `style` | Style | one of: `0` Wheel, `1` Seek bar, `2` Ratings bar |
| `title` | Title | text, number or '=expr' |
| `minValue` | Minimum value | text, number or '=expr' |
| `maxValue` | Maximum value | text, number or '=expr' |
| `initialValue` | Initial value | text, number or '=expr' |
| `varResultValue` | Selected value | variable name (bare word) — output (output) |

#### Template

```yaml
- id: dialog_number
  block: DialogNumber
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  style:  # Style — 0=Wheel, 1=Seek bar, 2=Ratings bar
  title:  # Title — text, number or '=expr'
  minValue:  # Minimum value — text, number or '=expr'
  maxValue:  # Maximum value — text, number or '=expr'
  initialValue:  # Initial value — text, number or '=expr'
  varResultValue:  # Selected value — variable name (bare word) — output
```

### DialogWeb

**Dialog web?** — Show web page dialog and await user decision.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/dialog_web.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `allowed` | Allowed | one of: `0x1` Network loads, `0x2` JavaScript, `0x4` DOM storage, `0x8` Geolocation, `0x10` Content access, `0x20` File access, `0x40` Custom deep links, `0x80` File chooser (Android 5+) |
| `url` | Page URL | text, number or '=expr' |
| `body` | HTML page | text, number or '=expr' |
| `regex` | Regular expression | text, number or '=expr' |
| `account` | Basic authorization account | text, number or '=expr' |
| `alias` | Keychain alias | text, number or '=expr' |
| `userAgent` | User agent | text, number or '=expr' |
| `viewport` | Viewport | true/false (stored as 1/0) or '=expr' |
| `varResultUrl` | Result page URL | variable name (bare word) — output (output) |
| `varResultTitle` | Result page title | variable name (bare word) — output (output) |

#### Template

```yaml
- id: dialog_web
  block: DialogWeb
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  allowed:  # Allowed — 0x1=Network loads, 0x2=JavaScript, 0x4=DOM storage, 0x8=Geolocation, 0x10=Content access, 0x20=File access, …
  url:  # Page URL — text, number or '=expr'
  body:  # HTML page — text, number or '=expr'
  regex:  # Regular expression — text, number or '=expr'
  account:  # Basic authorization account — text, number or '=expr'
  alias:  # Keychain alias — text, number or '=expr'
  userAgent:  # User agent — text, number or '=expr'
  viewport:  # Viewport — true/false (stored as 1/0) or '=expr'
  varResultUrl:  # Result page URL — variable name (bare word) — output
  varResultTitle:  # Result page title — variable name (bare word) — output
```

### DisplayMetricsGet

**Display metrics get?** — Get display metrics such as size, rotation and density.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/display_metrics_get.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `displayId` | Display id | text, number or '=expr' |
| `varBounds` | Array of bounds (pixels) | variable name (bare word) — output (output) |
| `varDensity` | Density factor | variable name (bare word) — output (output) |
| `varRotation` | Rotation (°) | variable name (bare word) — output (output) |
| `varRefreshRate` | Refresh rate (Hz) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: display_metrics_get
  block: DisplayMetricsGet
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  displayId:  # Display id — text, number or '=expr'
  varBounds:  # Array of bounds (pixels) — variable name (bare word) — output
  varDensity:  # Density factor — variable name (bare word) — output
  varRotation:  # Rotation (°) — variable name (bare word) — output
  varRefreshRate:  # Refresh rate (Hz) — variable name (bare word) — output
```

### DisplayOn

**Display on?** — Check if a display is turned on.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/display_on.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `displayId` | Display id | text, number or '=expr' |

#### Template

```yaml
- id: display_on
  block: DisplayOn
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  displayId:  # Display id — text, number or '=expr'
```

### DisplayQuery

**Display query** — Query connected displays.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/display_query.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `name` | Display name | text, number or '=expr' |
| `flags` | Flags | one of: `0x2` Secure, `0x4` Public (Android 4.4+), `0x8` Presentation (Android 4.4+), `0x10` Rectangular (Android 5+) |
| `connection` | Connection (Android 12+) | one of: `0x1` Unknown, `0x2` Built in, `0x4` Direct, `0x8` Transitive |
| `varDisplayIds` | Array of display ids | variable name (bare word) — output (output) |
| `varDisplayNames` | Array of display names | variable name (bare word) — output (output) |

#### Template

```yaml
- id: display_query
  block: DisplayQuery
  onComplete: <next block id>  # OK — next block after this action
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  name:  # Display name — text, number or '=expr'
  flags:  # Flags — 0x2=Secure, 0x4=Public (Android 4.4+), 0x8=Presentation (Android 4.4+), 0x10=Rectangular (Android 5+)
  connection:  # Connection (Android 12+) — 0x1=Unknown, 0x2=Built in, 0x4=Direct, 0x8=Transitive
  varDisplayIds:  # Array of display ids — variable name (bare word) — output
  varDisplayNames:  # Array of display names — variable name (bare word) — output
```

### DreamCreated

**Screensaver created** — A new screensaver interface has been created.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/dream_created.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `varInterfaceUri` | Interface URI | variable name (bare word) — output (output) |
| `varFeatures` | Flags | variable name (bare word) — output (output) |

#### Template

```yaml
- id: dream_created
  block: DreamCreated
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  varInterfaceUri:  # Interface URI — variable name (bare word) — output
  varFeatures:  # Flags — variable name (bare word) — output
```

### DreamSetup

**Screensaver setup** — User has chosen a screensaver interface.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/dream_setup.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `title` | Title | text, number or '=expr' |
| `flags` | Flags | one of: `0x1` Interactive, `0x2` Fullscreen, `0x4` Screen bright |

#### Template

```yaml
- id: dream_setup
  block: DreamSetup
  onComplete: <next block id>  # OK — next block after this action
  title:  # Title — text, number or '=expr'
  flags:  # Flags — 0x1=Interactive, 0x2=Fullscreen, 0x4=Screen bright
```

### FeatureUsage

**Feature usage** — Get system feature usage statistics, e.g. screen on/off, locked/unlocked.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/feature_usage.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `minTimestamp` | Minimum timestamp | time in seconds since epoch ('=Now', '=date(...)')  |
| `maxTimestamp` | Maximum timestamp | time in seconds since epoch ('=Now', '=date(...)')  |
| `interval` | Interval | one of: `4` Best fit for given range, `0` Daily, `1` Weekly, `2` Monthly, `3` Yearly |
| `statistic` | Statistic | one of: `15` Screen interactive, `16` Screen non-interactive, `17` Keyguard shown, `18` Keyguard hidden |
| `varUsageCount` | Usage count | variable name (bare word) — output (output) |
| `varUsageDuration` | Usage duration (seconds) | variable name (bare word) — output (output) |
| `varLastUsedTimestamp` | Last used (timestamp) | variable name (bare word) — output (output) |
| `varStatsStartTimestamp` | Stats start (timestamp) | variable name (bare word) — output (output) |
| `varStatsEndTimestamp` | Stats end (timestamp) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: feature_usage
  block: FeatureUsage
  onComplete: <next block id>  # OK — next block after this action
  minTimestamp:  # Minimum timestamp — time in seconds since epoch ('=Now', '=date(...)') 
  maxTimestamp:  # Maximum timestamp — time in seconds since epoch ('=Now', '=date(...)') 
  interval:  # Interval — 4=Best fit for given range, 0=Daily, 1=Weekly, 2=Monthly, 3=Yearly
  statistic:  # Statistic — 15=Screen interactive, 16=Screen non-interactive, 17=Keyguard shown, 18=Keyguard hidden
  varUsageCount:  # Usage count — variable name (bare word) — output
  varUsageDuration:  # Usage duration (seconds) — variable name (bare word) — output
  varLastUsedTimestamp:  # Last used (timestamp) — variable name (bare word) — output
  varStatsStartTimestamp:  # Stats start (timestamp) — variable name (bare word) — output
  varStatsEndTimestamp:  # Stats end (timestamp) — variable name (bare word) — output
```

### FingerprintGesture

**Fingerprint gesture** — Await a fingerprint scanner gesture.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/fingerprint_gesture.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `gestures` | Gestures | one of: `0x1` Swipe right, `0x2` Swipe left, `0x4` Swipe up, `0x8` Swipe down |
| `varGesturePerformed` | Gesture performed | variable name (bare word) — output (output) |

#### Template

```yaml
- id: fingerprint_gesture
  block: FingerprintGesture
  onComplete: <next block id>  # OK — next block after this action
  gestures:  # Gestures — 0x1=Swipe right, 0x2=Swipe left, 0x4=Swipe up, 0x8=Swipe down
  varGesturePerformed:  # Gesture performed — variable name (bare word) — output
```

### FloatingButtonShow

**Floating button show** — Show a button in a floating toolbar.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/floating_button_show.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `iconUri` | Icon | text, number or '=expr' |
| `color` | Color | ARGB color number, e.g. 0xFF00FF00 as '=0xFF00FF00' |

#### Template

```yaml
- id: floating_button_show
  block: FloatingButtonShow
  onComplete: <next block id>  # OK — next block after this action
  iconUri:  # Icon — text, number or '=expr'
  color:  # Color — ARGB color number, e.g. 0xFF00FF00 as '=0xFF00FF00'
```

### Fullscreen

**Fullscreen?** — Await low profile, hidden navigation or fullscreen.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/fullscreen.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `visibility` | Visibility | one of: `0x1` Low profile, `0x2` Hide navigation, `0x4` Fullscreen |

#### Template

```yaml
- id: fullscreen
  block: Fullscreen
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  visibility:  # Visibility — 0x1=Low profile, 0x2=Hide navigation, 0x4=Fullscreen
```

### HardwareKeyboardVisible

**Hardware keyboard visible?** — Check if the physical keyboard is visible/extended.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/hardware_keyboard_visible.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |

#### Template

```yaml
- id: hardware_keyboard_visible
  block: HardwareKeyboardVisible
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
```

### IconPick

**Icon pick?** — Let user pick an icon.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/icon_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `initialIconUri` | Initial icon | text, number or '=expr' |
| `varIconUri` | Picked icon | variable name (bare word) — output (output) |
| `varIconChar` | Picked icon id (deprecated) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: icon_pick
  block: IconPick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  initialIconUri:  # Initial icon — text, number or '=expr'
  varIconUri:  # Picked icon — variable name (bare word) — output
  varIconChar:  # Picked icon id (deprecated) — variable name (bare word) — output
```

### InspectLayout

**Inspect layout** — Inspect the layout of the user interface shown on screen.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/inspect_layout.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When UI layout changed; app default `0` |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `displayId` | Display id (Android 11+) | text, number or '=expr' |
| `schema` | XML schema | one of: `http://schemas.android.com/apk/res/android/layout` Active window layout, `http://schemas.android.com/apk/res/android/display` Display windows (Android 5+) |
| `xpathExpression` | XPath expression | text, number or '=expr' |
| `strict` | Strict | true/false (stored as 1/0) or '=expr' |
| `resultType` | Result type | one of: `{http://www.w3.org/1999/XSL/Transform}NUMBER` Number, `{http://www.w3.org/1999/XSL/Transform}STRING` String, `{http://www.w3.org/1999/XSL/Transform}BOOLEAN` Boolean, `{http://www.w3.org/1999/XSL/Transform}NODESET` Node-set, `{http://www.w3.org/1999/XSL/Transform}NODE` Node |
| `varResult` | Result | variable name (bare word) — output (output) |

#### Template

```yaml
- id: inspect_layout
  block: InspectLayout
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 0  # Proceed — 0=Immediately, 1=When UI layout changed
  packageName:  # Package — app package name text, e.g. com.android.chrome
  displayId:  # Display id (Android 11+) — text, number or '=expr'
  schema:  # XML schema — http://schemas.android.com/apk/res/android/layout=Active window layout, http://schemas.android.com/apk/res/android/display=Display windows (Android 5+)
  xpathExpression:  # XPath expression — text, number or '=expr'
  strict:  # Strict — true/false (stored as 1/0) or '=expr'
  resultType:  # Result type — {http://www.w3.org/1999/XSL/Transform}NUMBER=Number, {http://www.w3.org/1999/XSL/Transform}STRING=String, {http://www.w3.org/1999/XSL/Transform}BOOLEAN=Boolean, {http://www.w3.org/1999/XSL/Transform}NODESET=Node-set, {http://www.w3.org/1999/XSL/Transform}NODE=Node
  varResult:  # Result — variable name (bare word) — output
```

### InspectTextEdit

**Inspect text edit** — Await changes in a text field.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/inspect_text_edit.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `inputType` | Input type | one of: `0x1` Text, `0x20001` Multiline text, `0x1001` Capitalized text, `0x21001` Capitalized multiline text, `0x2001` Capitalized words text, `0x22001` Capitalized words multiline text, `0x4001` Capitalized sentences text, `0x24001` Capitalized sentences multiline text, `0x2` Number, `0x1002` Signed number, `0x2002` Decimal number, `0x3002` Signed decimal number, `0x11` URI, `0x21` E-mail address, `0x81` Password, `0x91` Visible password, `0x12` PIN, `0x3` Phone number, `0xc1` Phonetic, `0x61` Person name, `0x71` Postal address, `0x4` Date and time, `0x14` Date only, `0x24` Time only |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `varNewText` | Text after change | variable name (bare word) — output (output) |
| `varOldText` | Text before change | variable name (bare word) — output (output) |
| `varSelectionStart` | Selection start | variable name (bare word) — output (output) |
| `varSelectionEnd` | Selection end | variable name (bare word) — output (output) |
| `varTextMaxLength` | Maximum text length (Android 5+) | variable name (bare word) — output (output) |
| `varInputType` | Input type | variable name (bare word) — output (output) |
| `varPackageName` | Package | variable name (bare word) — output (output) |

#### Template

```yaml
- id: inspect_text_edit
  block: InspectTextEdit
  onComplete: <next block id>  # OK — next block after this action
  inputType:  # Input type — 0x1=Text, 0x20001=Multiline text, 0x1001=Capitalized text, 0x21001=Capitalized multiline text, 0x2001=Capitalized words text, 0x22001=Capitalized words multiline text, …
  packageName:  # Package — app package name text, e.g. com.android.chrome
  varNewText:  # Text after change — variable name (bare word) — output
  varOldText:  # Text before change — variable name (bare word) — output
  varSelectionStart:  # Selection start — variable name (bare word) — output
  varSelectionEnd:  # Selection end — variable name (bare word) — output
  varTextMaxLength:  # Maximum text length (Android 5+) — variable name (bare word) — output
  varInputType:  # Input type — variable name (bare word) — output
  varPackageName:  # Package — variable name (bare word) — output
```

### Interact

**Interact** — Interact with the user interface shown on screen.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/interact.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When UI element appeared; app default `0` |
| `action` | Action | one of: `0x0` Inspect (Deprecated), `0x1` Focus, `0x2` Clear focus, `0x4` Select, `0x8` Clear selection, `0x10` Click (Android 4.1+), `0x20` Long click (Android 4.1+), `0x40` Accessibility focus (Android 4.1+), `0x80` Clear accessibility focus (Android 4.1+), `0x100` Next at movement granularity (Android 4.1+), `0x200` Previous at movement granularity (Android 4.1+), `0x400` Next HTML element (Android 4.1+), `0x800` Previous HTML element (Android 4.1+), `0x1000` Scroll forward (Android 4.1+), `0x2000` Scroll backward (Android 4.1+), `0x4000` Copy (Android 4.3+), `0x8000` Paste (Android 4.3+), `0x10000` Cut (Android 4.3+), `0x20000` Set selection (Android 4.3+), `0x40000` Expand (Android 4.4+), `0x80000` Collapse (Android 4.4+), `0x100000` Dismiss (Android 4.4+), `0x200000` Set text (Android 5+), `0x400001` Show on screen (Android 6+), `0x400002` Scroll to position (Android 6+), `0x400003` Scroll up (Android 6+), `0x400004` Scroll left (Android 6+), `0x400005` Scroll down (Android 6+), `0x400006` Scroll right (Android 6+), `0x400007` Context click (Android 6+), `0x400008` Set progress (Android 7+), `0x400009` Move window (Android 8+), `0x40000a` Show tooltip (Android 9+), `0x40000b` Hide tooltip (Android 9+), `0x40000c` Page up (Android 10+), `0x40000d` Page left (Android 10+), `0x40000e` Page down (Android 10+), `0x40000f` Page right (Android 10+), `0x400010` Press and hold (Android 11+), `0x400011` IME enter (Android 11+), `0x1000001` Back (Android 4.1+), `0x1000002` Home (Android 4.1+), `0x1000003` Recents (Android 4.1+), `0x1000004` Notifications (Android 4.1+), `0x1000005` Quick settings (Android 4.2+), `0x1000006` Power dialog (Android 5+), `0x1000007` Toggle split-screen (Android 7—12), `0x1000008` Lock screen (Android 9+), `0x1000009` Take screenshot (Android 9+), `0x100000a` Keycode headset-hook (Android 12+), `0x100000b` Accessibility button (Android 12+), `0x100000c` Accessibility button chooser (Android 12+), `0x100000d` Accessibility shortcut (Android 12+), `0x100000e` Accessibility all apps (Android 12+), `0x100000f` Dismiss notification shade (Android 12+), `0x2000001` Close system dialogs (Android 11-), `0x2000002` Show input method picker, `0x2000003` Show audio volume UI, `0x2000004` Show soft input |
| `argX` | ArgX | text, number or '=expr' |
| `argY` | ArgY | text, number or '=expr' |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `displayId` | Display id (Android 11+) | text, number or '=expr' |
| `schema` | XML schema | one of: `http://schemas.android.com/apk/res/android/layout` Active window layout, `http://schemas.android.com/apk/res/android/display` Display windows (Android 5+) |
| `xpathExpression` | XPath expression | text, number or '=expr' |
| `strict` | Strict | true/false (stored as 1/0) or '=expr' |
| `varContent` | Inspected content | variable name (bare word) — output (output) |

#### Template

```yaml
- id: interact
  block: Interact
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 0  # Proceed — 0=Immediately, 1=When UI element appeared
  action:  # Action — 0x0=Inspect (Deprecated), 0x1=Focus, 0x2=Clear focus, 0x4=Select, 0x8=Clear selection, 0x10=Click (Android 4.1+), …
  argX:  # ArgX — text, number or '=expr'
  argY:  # ArgY — text, number or '=expr'
  packageName:  # Package — app package name text, e.g. com.android.chrome
  displayId:  # Display id (Android 11+) — text, number or '=expr'
  schema:  # XML schema — http://schemas.android.com/apk/res/android/layout=Active window layout, http://schemas.android.com/apk/res/android/display=Display windows (Android 5+)
  xpathExpression:  # XPath expression — text, number or '=expr'
  strict:  # Strict — true/false (stored as 1/0) or '=expr'
  varContent:  # Inspected content — variable name (bare word) — output
```

### InteractTouch

**Interact touch** — Simulate user interface gesture.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/interact_touch.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `displayId` | Display id (Android 11+) | text, number or '=expr' |
| `gesture` | Gesture | one of: `1` Click, `2` Long click, `3` Double click, `4` Swipe, `5` Zoom in, `6` Zoom out |
| `arg7` |  | text, number or '=expr' |
| `arg8` |  | text, number or '=expr' |
| `arg9` |  | text, number or '=expr' |
| `arg10` |  | text, number or '=expr' |
| `speed` | Pointer speed | text, number or '=expr' |

#### Template

```yaml
- id: interact_touch
  block: InteractTouch
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  displayId:  # Display id (Android 11+) — text, number or '=expr'
  gesture:  # Gesture — 1=Click, 2=Long click, 3=Double click, 4=Swipe, 5=Zoom in, 6=Zoom out
  arg7:  #  — text, number or '=expr'
  arg8:  #  — text, number or '=expr'
  arg9:  #  — text, number or '=expr'
  arg10:  #  — text, number or '=expr'
  speed:  # Pointer speed — text, number or '=expr'
```

### InterfaceAdapterUpdate

**Interface adapter update** — Update the properties of an adapter view within a custom interface.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/interface_layout_update.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `interfaceUri` | Interface URI | text, number or '=expr' |
| `adapterViewId` | Adapter UI element id | text, number or '=expr' |
| `itemCount` | Item count | text, number or '=expr' |
| `invalidate` | Invalidate | true/false (stored as 1/0) or '=expr' |
| `varItemCount` | Item count | variable name (bare word) |

#### Template

```yaml
- id: interface_adapter_update
  block: InterfaceAdapterUpdate
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  interfaceUri:  # Interface URI — text, number or '=expr'
  adapterViewId:  # Adapter UI element id — text, number or '=expr'
  itemCount:  # Item count — text, number or '=expr'
  invalidate:  # Invalidate — true/false (stored as 1/0) or '=expr'
  varItemCount:  # Item count — variable name (bare word)
```

### InterfaceClicked

**Interface clicked** — Await a custom interface to be clicked.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/interface_clicked.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `interfaceUri` | Interface URI | text, number or '=expr' |
| `varViewId` | UI element id | variable name (bare word) — output (output) |
| `varItemPosition` | Item position | variable name (bare word) — output (output) |
| `varChecked` | Checked (Android 12+) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: interface_clicked
  block: InterfaceClicked
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  interfaceUri:  # Interface URI — text, number or '=expr'
  varViewId:  # UI element id — variable name (bare word) — output
  varItemPosition:  # Item position — variable name (bare word) — output
  varChecked:  # Checked (Android 12+) — variable name (bare word) — output
```

### InterfaceItemRequest

**Interface item request** — Awaits a request for an adapter item layout in a custom interface.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/interface_item_request.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `interfaceUri` | Interface URI | text, number or '=expr' |
| `adapterViewId` | Adapter UI element id | text, number or '=expr' |
| `varItemPosition` | Item position | variable name (bare word) — output (output) |

#### Template

```yaml
- id: interface_item_request
  block: InterfaceItemRequest
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  interfaceUri:  # Interface URI — text, number or '=expr'
  adapterViewId:  # Adapter UI element id — text, number or '=expr'
  varItemPosition:  # Item position — variable name (bare word) — output
```

### InterfaceLayoutUpdate

**Interface layout update** — Updates the layout of a custom interface.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/interface_layout_update.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `interfaceUri` | Interface URI | text, number or '=expr' |
| `adapterViewId` | Adapter UI element id | text, number or '=expr' |
| `itemPosition` | Item position | text, number or '=expr' |
| `layoutXml` | Layout XML | text, number or '=expr' |
| `varItemInterfaceUri` |  | variable name (bare word) |

#### Template

```yaml
- id: interface_layout_update
  block: InterfaceLayoutUpdate
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  interfaceUri:  # Interface URI — text, number or '=expr'
  adapterViewId:  # Adapter UI element id — text, number or '=expr'
  itemPosition:  # Item position — text, number or '=expr'
  layoutXml:  # Layout XML — text, number or '=expr'
  varItemInterfaceUri:  #  — variable name (bare word)
```

### InterfaceRequest

**Interface request** — Awaits a request for an initial or updated layout for a custom interface.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/interface_request.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `interfaceUri` | Interface URI | text, number or '=expr' |
| `varMinWidth` | Minimum width (DIP) | variable name (bare word) — output (output) |
| `varMinHeight` | Minimum height (DIP) | variable name (bare word) — output (output) |
| `varMaxWidth` | Maximum width (DIP) | variable name (bare word) — output (output) |
| `varMaxHeight` | Maximum height (DIP) | variable name (bare word) — output (output) |
| `varDisplayId` | Display id | variable name (bare word) — output (output) |

#### Template

```yaml
- id: interface_request
  block: InterfaceRequest
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  interfaceUri:  # Interface URI — text, number or '=expr'
  varMinWidth:  # Minimum width (DIP) — variable name (bare word) — output
  varMinHeight:  # Minimum height (DIP) — variable name (bare word) — output
  varMaxWidth:  # Maximum width (DIP) — variable name (bare word) — output
  varMaxHeight:  # Maximum height (DIP) — variable name (bare word) — output
  varDisplayId:  # Display id — variable name (bare word) — output
```

### KeyPressed

**Key pressed** — Await key/button press or release.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/key_pressed.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `keyCodes` | Key codes | one of: `1` Soft left, `2` Soft right, `3` Navigation home, `4` Navigation back, `5` Call, `6` End call, `7` 0, `8` 1, `9` 2, `10` 3, `11` 4, `12` 5, `13` 6, `14` 7, `15` 8, `16` 9, `17` *, `18` #, `19` D-pad up, `20` D-pad down, `21` D-pad left, `22` D-pad right, `23` D-pad center, `24` Volume up, `25` Volume down, `26` Power, `27` Camera, `28` Clear, `29` A, `30` B, `31` C, `32` D, `33` E, `34` F, `35` G, `36` H, `37` I, `38` J, `39` K, `40` L, `41` M, `42` N, `43` O, `44` P, `45` Q, `46` R, `47` S, `48` T, `49` U, `50` V, `51` W, `52` X, `53` Y, `54` Z, `55` Comma, `56` Period, `57` Alt left, `58` Alt right, `59` Shift left, `60` Shift right, `61` Tab, `62` Space, `63` Symbol, `64` Explorer, `65` Envelope, `66` Enter, `67` Backspace, `68` Grave, `69` Minus, `70` Equals, `71` Bracket left, `72` Bracket right, `73` Backslash, `74` Semicolon, `75` Apostrophe, `76` Slash, `77` At sign, `78` Number, `79` Headset hook, `80` Camera focus, `81` Plus, `82` Menu, `83` Notification, `84` Search, `85` Media play/pause, `86` Media stop, `87` Media next, `88` Media previous, `89` Media rewind, `90` Media fastforward, `91` Mute, `92` Page up, `93` Page down, `94` Picture symbols, `95` Switch charset, `96` Gamepad A, `97` Gamepad B, `98` Gamepad C, `99` Gamepad X, `100` Gamepad Y, `101` Gamepad Z, `102` Gamepad L1, `103` Gamepad R1, `104` Gamepad L2, `105` Gamepad R2, `106` Gamepad thumb left, `107` Gamepad thumb right, `108` Gamepad start, `109` Gamepad select, `110` Gamepad mode, `111` Escape, `112` Forward delete, `113` Ctrl left, `114` Ctrl right, `115` Caps lock, `116` Scroll lock, `117` Meta left, `118` Meta right, `119` Function, `120` Print screen, `121` Pause/break, `122` Home, `123` End, `124` Insert, `125` Forward, `126` Media play, `127` Media pause, `128` Media close, `129` Media eject, `130` Media record, `131` F1, `132` F2, `133` F3, `134` F4, `135` F5, `136` F6, `137` F7, `138` F8, `139` F9, `140` F10, `141` F11, `142` F12, `143` Num lock, `144` Keypad 0, `145` Keypad 1, `146` Keypad 2, `147` Keypad 3, `148` Keypad 4, `149` Keypad 5, `150` Keypad 6, `151` Keypad 7, `152` Keypad 8, `153` Keypad 9, `154` Keypad divide, `155` Keypad multiply, `156` Keypad subtract, `157` Keypad add, `158` Keypad dot, `159` Keypad comma, `160` Keypad enter, `161` Keypad equals, `162` Keypad parenthesis left, `163` Keypad parenthesis right, `164` Volume mute, `165` Info, `166` Channel up, `167` Channel down, `168` Zoom in, `169` Zoom out, `170` TV, `171` Window, `172` Guide, `173` DVR, `174` Bookmark, `175` Captions, `176` Settings, `177` TV power, `178` TV input, `179` STB power, `180` STB input, `181` AVR power, `182` AVR input, `183` Programmable red, `184` Programmable green, `185` Programmable yellow, `186` Programmable blue, `187` App switch, `188` Gamepad generic #1, `189` Gamepad generic #2, `190` Gamepad generic #3, `191` Gamepad generic #4, `192` Gamepad generic #5, `193` Gamepad generic #6, `194` Gamepad generic #7, `195` Gamepad generic #8, `196` Gamepad generic #9, `197` Gamepad generic #10, `198` Gamepad generic #11, `199` Gamepad generic #12, `200` Gamepad generic #13, `201` Gamepad generic #14, `202` Gamepad generic #15, `203` Gamepad generic #16, `204` Language switch, `205` Manner mode, `206` 3D mode, `207` Contacts, `208` Calendar, `209` Music, `210` Calculator, `211` Japanese full-width / half-width, `212` Japanese alphanumeric, `213` Japanese non-conversion, `214` Japanese conversion, `215` Japanese katakana / hiragana, `216` Japanese Yen, `217` Japanese Ro, `218` Japanese kana, `219` Assist, `220` Brightness down, `221` Brightness up, `222` Audio track, `223` Sleep, `224` Wakeup, `225` Pairing, `226` Media top menu, `227` 11, `228` 12, `229` Channel last, `230` TV data service, `231` Voice assist, `232` TV radio, `233` TV teletext, `234` TV numeric entry, `235` TV analog terrestrial, `236` TV digital terrestrial, `237` TV satellite, `238` TV satellite BS, `239` TV satellite CS, `240` TV satellite service, `241` TV toggle network, `242` TV antenna/cable, `243` TV input HDMI #1, `244` TV input HDMI #2, `245` TV input HDMI #3, `246` TV input HDMI #4, `247` TV input composite #1, `248` TV input composite #2, `249` TV input component #1, `250` TV input component #2, `251` TV input VGA, `252` TV audio description, `253` TV audio description mixing volume up, `254` TV audio description mixing volume down, `255` TV zoom mode, `256` TV contents menu, `257` TV media context menu, `258` TV timer programming, `259` Help, `260` Navigate previous, `261` Navigate next, `262` Navigate in, `263` Navigate out, `264` Stem primary, `265` Stem #1, `266` Stem #2, `267` Stem #3, `268` D-pad up-left, `269` D-pad down-left, `270` D-pad up-right, `271` D-pad down-right, `272` Media skip forward, `273` Media skip backward, `274` Media step forward, `275` Media step backward, `276` Soft sleep, `277` Cut, `278` Copy, `279` Paste, `280` Navigation up, `281` Navigation down, `282` Navigation left, `283` Navigation right, `284` Show all apps |
| `modifiers` | Key modifiers | one of: `0` No modifiers, `0x1` Shift, `0x40` @string/keycode_shift_left, `0x80` @string/keycode_shift_right, `0x2` Alt, `0x10` @string/keycode_alt_left, `0x20` @string/keycode_alt_right, `0x1000` Ctrl, `0x2000` @string/keycode_ctrl_left, `0x4000` @string/keycode_ctrl_right, `0x10000` Meta, `0x20000` @string/keycode_meta_left, `0x40000` @string/keycode_meta_right, `0x8` @string/keycode_function, `0x4` @string/keycode_sym, `0x100000` @string/keycode_caps_lock, `0x200000` @string/keycode_num_lock, `0x400000` @string/keycode_scroll_lock |
| `flags` | Flags | one of: `0` No flags, `0x2` Soft keyboard, `0x8` From system, `0x10` Editor action, `0x40` Virtual hard key, `0x80` Long press, `0x400` Fallback |
| `consume` | Consume | true/false (stored as 1/0) or '=expr' |
| `varKeyCode` | Pressed key code | variable name (bare word) — output (output) |
| `varMetaState` | Pressed key modifiers | variable name (bare word) — output (output) |
| `varUnicodeChar` | Unicode character code | variable name (bare word) — output (output) |
| `varDeadChar` | Dead character code | variable name (bare word) — output (output) |

#### Template

```yaml
- id: key_pressed
  block: KeyPressed
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  keyCodes:  # Key codes — 1=Soft left, 2=Soft right, 3=Navigation home, 4=Navigation back, 5=Call, 6=End call, …
  modifiers:  # Key modifiers — 0=No modifiers, 0x1=Shift, 0x40=@string/keycode_shift_left, 0x80=@string/keycode_shift_right, 0x2=Alt, 0x10=@string/keycode_alt_left, …
  flags:  # Flags — 0=No flags, 0x2=Soft keyboard, 0x8=From system, 0x10=Editor action, 0x40=Virtual hard key, 0x80=Long press, …
  consume:  # Consume — true/false (stored as 1/0) or '=expr'
  varKeyCode:  # Pressed key code — variable name (bare word) — output
  varMetaState:  # Pressed key modifiers — variable name (bare word) — output
  varUnicodeChar:  # Unicode character code — variable name (bare word) — output
  varDeadChar:  # Dead character code — variable name (bare word) — output
```

### KeySend

**Key send** — Simulate a key/button press or release.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/key_send.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `method` | Method | one of: `0` Input method, `1` Accessibility (Android 13+); app default `0` |
| `action` | Action | one of: `0` Down, `1` Up, `-1` Down & up |
| `keyCode` | Key code | one of: `1` Soft left, `2` Soft right, `3` Navigation home, `4` Navigation back, `5` Call, `6` End call, `7` 0, `8` 1, `9` 2, `10` 3, `11` 4, `12` 5, `13` 6, `14` 7, `15` 8, `16` 9, `17` *, `18` #, `19` D-pad up, `20` D-pad down, `21` D-pad left, `22` D-pad right, `23` D-pad center, `24` Volume up, `25` Volume down, `26` Power, `27` Camera, `28` Clear, `29` A, `30` B, `31` C, `32` D, `33` E, `34` F, `35` G, `36` H, `37` I, `38` J, `39` K, `40` L, `41` M, `42` N, `43` O, `44` P, `45` Q, `46` R, `47` S, `48` T, `49` U, `50` V, `51` W, `52` X, `53` Y, `54` Z, `55` Comma, `56` Period, `57` Alt left, `58` Alt right, `59` Shift left, `60` Shift right, `61` Tab, `62` Space, `63` Symbol, `64` Explorer, `65` Envelope, `66` Enter, `67` Backspace, `68` Grave, `69` Minus, `70` Equals, `71` Bracket left, `72` Bracket right, `73` Backslash, `74` Semicolon, `75` Apostrophe, `76` Slash, `77` At sign, `78` Number, `79` Headset hook, `80` Camera focus, `81` Plus, `82` Menu, `83` Notification, `84` Search, `85` Media play/pause, `86` Media stop, `87` Media next, `88` Media previous, `89` Media rewind, `90` Media fastforward, `91` Mute, `92` Page up, `93` Page down, `94` Picture symbols, `95` Switch charset, `96` Gamepad A, `97` Gamepad B, `98` Gamepad C, `99` Gamepad X, `100` Gamepad Y, `101` Gamepad Z, `102` Gamepad L1, `103` Gamepad R1, `104` Gamepad L2, `105` Gamepad R2, `106` Gamepad thumb left, `107` Gamepad thumb right, `108` Gamepad start, `109` Gamepad select, `110` Gamepad mode, `111` Escape, `112` Forward delete, `113` Ctrl left, `114` Ctrl right, `115` Caps lock, `116` Scroll lock, `117` Meta left, `118` Meta right, `119` Function, `120` Print screen, `121` Pause/break, `122` Home, `123` End, `124` Insert, `125` Forward, `126` Media play, `127` Media pause, `128` Media close, `129` Media eject, `130` Media record, `131` F1, `132` F2, `133` F3, `134` F4, `135` F5, `136` F6, `137` F7, `138` F8, `139` F9, `140` F10, `141` F11, `142` F12, `143` Num lock, `144` Keypad 0, `145` Keypad 1, `146` Keypad 2, `147` Keypad 3, `148` Keypad 4, `149` Keypad 5, `150` Keypad 6, `151` Keypad 7, `152` Keypad 8, `153` Keypad 9, `154` Keypad divide, `155` Keypad multiply, `156` Keypad subtract, `157` Keypad add, `158` Keypad dot, `159` Keypad comma, `160` Keypad enter, `161` Keypad equals, `162` Keypad parenthesis left, `163` Keypad parenthesis right, `164` Volume mute, `165` Info, `166` Channel up, `167` Channel down, `168` Zoom in, `169` Zoom out, `170` TV, `171` Window, `172` Guide, `173` DVR, `174` Bookmark, `175` Captions, `176` Settings, `177` TV power, `178` TV input, `179` STB power, `180` STB input, `181` AVR power, `182` AVR input, `183` Programmable red, `184` Programmable green, `185` Programmable yellow, `186` Programmable blue, `187` App switch, `188` Gamepad generic #1, `189` Gamepad generic #2, `190` Gamepad generic #3, `191` Gamepad generic #4, `192` Gamepad generic #5, `193` Gamepad generic #6, `194` Gamepad generic #7, `195` Gamepad generic #8, `196` Gamepad generic #9, `197` Gamepad generic #10, `198` Gamepad generic #11, `199` Gamepad generic #12, `200` Gamepad generic #13, `201` Gamepad generic #14, `202` Gamepad generic #15, `203` Gamepad generic #16, `204` Language switch, `205` Manner mode, `206` 3D mode, `207` Contacts, `208` Calendar, `209` Music, `210` Calculator, `211` Japanese full-width / half-width, `212` Japanese alphanumeric, `213` Japanese non-conversion, `214` Japanese conversion, `215` Japanese katakana / hiragana, `216` Japanese Yen, `217` Japanese Ro, `218` Japanese kana, `219` Assist, `220` Brightness down, `221` Brightness up, `222` Audio track, `223` Sleep, `224` Wakeup, `225` Pairing, `226` Media top menu, `227` 11, `228` 12, `229` Channel last, `230` TV data service, `231` Voice assist, `232` TV radio, `233` TV teletext, `234` TV numeric entry, `235` TV analog terrestrial, `236` TV digital terrestrial, `237` TV satellite, `238` TV satellite BS, `239` TV satellite CS, `240` TV satellite service, `241` TV toggle network, `242` TV antenna/cable, `243` TV input HDMI #1, `244` TV input HDMI #2, `245` TV input HDMI #3, `246` TV input HDMI #4, `247` TV input composite #1, `248` TV input composite #2, `249` TV input component #1, `250` TV input component #2, `251` TV input VGA, `252` TV audio description, `253` TV audio description mixing volume up, `254` TV audio description mixing volume down, `255` TV zoom mode, `256` TV contents menu, `257` TV media context menu, `258` TV timer programming, `259` Help, `260` Navigate previous, `261` Navigate next, `262` Navigate in, `263` Navigate out, `264` Stem primary, `265` Stem #1, `266` Stem #2, `267` Stem #3, `268` D-pad up-left, `269` D-pad down-left, `270` D-pad up-right, `271` D-pad down-right, `272` Media skip forward, `273` Media skip backward, `274` Media step forward, `275` Media step backward, `276` Soft sleep, `277` Cut, `278` Copy, `279` Paste, `280` Navigation up, `281` Navigation down, `282` Navigation left, `283` Navigation right, `284` Show all apps |
| `modifiers` | Key modifiers | one of: `0x1` Shift, `0x40` @string/keycode_shift_left, `0x80` @string/keycode_shift_right, `0x2` Alt, `0x10` @string/keycode_alt_left, `0x20` @string/keycode_alt_right, `0x1000` Ctrl, `0x2000` @string/keycode_ctrl_left, `0x4000` @string/keycode_ctrl_right, `0x10000` Meta, `0x20000` @string/keycode_meta_left, `0x40000` @string/keycode_meta_right, `0x8` @string/keycode_function, `0x4` @string/keycode_sym, `0x100000` @string/keycode_caps_lock, `0x200000` @string/keycode_num_lock, `0x400000` @string/keycode_scroll_lock |

#### Template

```yaml
- id: key_send
  block: KeySend
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  method: 0  # Method — 0=Input method, 1=Accessibility (Android 13+)
  action:  # Action — 0=Down, 1=Up, -1=Down & up
  keyCode:  # Key code — 1=Soft left, 2=Soft right, 3=Navigation home, 4=Navigation back, 5=Call, 6=End call, …
  modifiers:  # Key modifiers — 0x1=Shift, 0x40=@string/keycode_shift_left, 0x80=@string/keycode_shift_right, 0x2=Alt, 0x10=@string/keycode_alt_left, 0x20=@string/keycode_alt_right, …
```

### KeySendCharacters

**Key send characters** — Simulate keyboard text input.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/key_send_characters.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `method` | Method | one of: `0` Input method, `1` Accessibility (Android 13+); app default `0` |
| `characters` | Characters | text, number or '=expr' |

#### Template

```yaml
- id: key_send_characters
  block: KeySendCharacters
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  method: 0  # Method — 0=Input method, 1=Accessibility (Android 13+)
  characters:  # Characters — text, number or '=expr'
```

### MediaButton

**Media button** — Wait for a media/headset button to be pressed.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/media_button.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `buttons` | Buttons | one of: `0x1` Headset hook, `0x2` Media play/pause, `0x4` Media stop, `0x8` Media next, `0x10` Media previous, `0x20` Media rewind, `0x40` Media fast forward, `0x80` Media play, `0x100` Media pause, `0x200` Media close, `0x400` Media eject, `0x800` Media record, `0x1000` Media audio track |
| `varButtonPressed` | Pressed button | variable name (bare word) — output (output) |
| `override` | Override | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: media_button
  block: MediaButton
  onComplete: <next block id>  # OK — next block after this action
  buttons:  # Buttons — 0x1=Headset hook, 0x2=Media play/pause, 0x4=Media stop, 0x8=Media next, 0x10=Media previous, 0x20=Media rewind, …
  varButtonPressed:  # Pressed button — variable name (bare word) — output
  override:  # Override — true/false (stored as 1/0) or '=expr'
```

### NightModeEnabled

**Night mode enabled?** — Check if night UI mode is enabled.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/night_mode_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |

#### Template

```yaml
- id: night_mode_enabled
  block: NightModeEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
```

### NightModeSetState

**Night mode set state** — Enable or disable night UI mode.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/night_mode_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Night mode | one of: `2` On, `1` Off, `0` Auto |

#### Template

```yaml
- id: night_mode_set_state
  block: NightModeSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # Night mode — 2=On, 1=Off, 0=Auto
```

### NotificationAction

**Notification action** — Present and await expanded notification action buttons.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/notification_action.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `primaryLabel` | Primary action label | text, number or '=expr' |
| `primaryIconUri` | Primary action icon (Android 6+) | text, number or '=expr' |
| `secondaryLabel` | Secondary action label | text, number or '=expr' |
| `secondaryIconUri` | Secondary action icon (Android 6+) | text, number or '=expr' |
| `tertiaryLabel` | Tertiary action label | text, number or '=expr' |
| `tertiaryIconUri` | Tertiary action icon (Android 6+) | text, number or '=expr' |
| `timeout` | Timeout | number of seconds or '=expr' |
| `varActionIndex` | Clicked action index | variable name (bare word) — output (output) |

#### Template

```yaml
- id: notification_action
  block: NotificationAction
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  primaryLabel:  # Primary action label — text, number or '=expr'
  primaryIconUri:  # Primary action icon (Android 6+) — text, number or '=expr'
  secondaryLabel:  # Secondary action label — text, number or '=expr'
  secondaryIconUri:  # Secondary action icon (Android 6+) — text, number or '=expr'
  tertiaryLabel:  # Tertiary action label — text, number or '=expr'
  tertiaryIconUri:  # Tertiary action icon (Android 6+) — text, number or '=expr'
  timeout:  # Timeout — number of seconds or '=expr'
  varActionIndex:  # Clicked action index — variable name (bare word) — output
```

### NotificationCancel

**Notification cancel** — Cancel a status bar notification.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/notification_cancel.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `key` | Notification id | text, number or '=expr' |

#### Template

```yaml
- id: notification_cancel
  block: NotificationCancel
  onComplete: <next block id>  # OK — next block after this action
  key:  # Notification id — text, number or '=expr'
```

### NotificationChannelPick

**Notification channel pick?** — Let user pick a notification channel.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/notification_channel_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `varChannelId` | Picked channel (UUID) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: notification_channel_pick
  block: NotificationChannelPick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  varChannelId:  # Picked channel (UUID) — variable name (bare word) — output
```

### NotificationInteract

**Notification interact** — Interact with a status bar notification.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/notification_interact.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `key` | Notification id | text, number or '=expr' |
| `action` | Action | one of: `0x1` Cancel, `0x2` Content, `0x3` Full screen, `0x4` Seen (Android 6+), `0x10000000` Action primary, `0x10000001` Action secondary, `0x10000002` Action tertiary, `0x10000003` Action quaternary, `0x10000004` Action quinary |
| `argX` | ArgX | text, number or '=expr' |

#### Template

```yaml
- id: notification_interact
  block: NotificationInteract
  onComplete: <next block id>  # OK — next block after this action
  key:  # Notification id — text, number or '=expr'
  action:  # Action — 0x1=Cancel, 0x2=Content, 0x3=Full screen, 0x4=Seen (Android 6+), 0x10000000=Action primary, 0x10000001=Action secondary, …
  argX:  # ArgX — text, number or '=expr'
```

### NotificationPosted

**Notification posted?** — Check if a status bar notification is posted.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/notification_posted.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately (Android 4.3+), `1` When transition; app default `1` |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `channelId` | Notification channel id (Android 8+) | text, number or '=expr' |
| `title` | Title | text, number or '=expr' |
| `visibility` | Visibility (Android 5+) | one of: `0x80000000` Secret, `0x1` Private, `0x2` Public |
| `flagsExclude` | Exclude flags | one of: `0x2` Ongoing event, `0x40` Foreground service, `0x100` Local only (Android 5+), `0x200` Group summary (Android 5+), `0x1000` Bubble (Android 10+), `0x40000` Promoted ongoing (Android 16+) |
| `picturePath` | Picture path (Android 4.1+) | file path text or '=expr' |
| `index` | Index (Android 4.3+) | text, number or '=expr' |
| `varPackageName` | Posted package | variable name (bare word) — output (output) |
| `varChannelId` | Notification channel id (Android 8+) | variable name (bare word) — output (output) |
| `varTitle` | Title | variable name (bare word) — output (output) |
| `varMessage` | Message | variable name (bare word) — output (output) |
| `varTicker` | Ticker text | variable name (bare word) — output (output) |
| `varAdditional` | Array of additional texts (deprecated) | variable name (bare word) — output (output) |
| `varPersonUris` | Array of person URIs | variable name (bare word) — output (output) |
| `varCategory` | Category | variable name (bare word) — output (output) |
| `varWhen` | When timestamp | variable name (bare word) — output (output) |
| `varExtras` | Dictionary of extras | variable name (bare word) — output (output) |
| `varActions` | Array of action labels | variable name (bare word) — output (output) |
| `varKey` | Notification id (Android 4.3+) | variable name (bare word) — output (output) |
| `varRemoveReason` | Removal reason (Android 8+) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: notification_posted
  block: NotificationPosted
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately (Android 4.3+), 1=When transition
  packageName:  # Package — app package name text, e.g. com.android.chrome
  channelId:  # Notification channel id (Android 8+) — text, number or '=expr'
  title:  # Title — text, number or '=expr'
  visibility:  # Visibility (Android 5+) — 0x80000000=Secret, 0x1=Private, 0x2=Public
  flagsExclude:  # Exclude flags — 0x2=Ongoing event, 0x40=Foreground service, 0x100=Local only (Android 5+), 0x200=Group summary (Android 5+), 0x1000=Bubble (Android 10+), 0x40000=Promoted ongoing (Android 16+)
  picturePath:  # Picture path (Android 4.1+) — file path text or '=expr'
  index:  # Index (Android 4.3+) — text, number or '=expr'
  varPackageName:  # Posted package — variable name (bare word) — output
  varChannelId:  # Notification channel id (Android 8+) — variable name (bare word) — output
  varTitle:  # Title — variable name (bare word) — output
  varMessage:  # Message — variable name (bare word) — output
  varTicker:  # Ticker text — variable name (bare word) — output
  varAdditional:  # Array of additional texts (deprecated) — variable name (bare word) — output
  varPersonUris:  # Array of person URIs — variable name (bare word) — output
  varCategory:  # Category — variable name (bare word) — output
  varWhen:  # When timestamp — variable name (bare word) — output
  varExtras:  # Dictionary of extras — variable name (bare word) — output
  varActions:  # Array of action labels — variable name (bare word) — output
  varKey:  # Notification id (Android 4.3+) — variable name (bare word) — output
  varRemoveReason:  # Removal reason (Android 8+) — variable name (bare word) — output
```

### NotificationShow

**Notification show** — Show a status bar notification.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/notification_show.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When dismissed, `2` When clicked; app default `0` |
| `title` | Title | text, number or '=expr' |
| `message` | Message | text, number or '=expr' |
| `shortCriticalText` | Short critical text (Android 16+) | text, number or '=expr' |
| `pictureUri` | Picture URI (Android 4.1+) | text, number or '=expr' |
| `personUri` | Person URI (Android 5+) | text, number or '=expr' |
| `smallIconUri` | Small icon | text, number or '=expr' |
| `largeIconUri` | Large icon | text, number or '=expr' |
| `primaryLayoutXml` | Collapsed layout XML | text, number or '=expr' |
| `bigLayoutXml` | Expanded layout XML (Android 7+) | text, number or '=expr' |
| `headsUpLayoutXml` | Heads-up layout XML (Android 7+) | text, number or '=expr' |
| `color` | Accent color (Android 5+) | ARGB color number, e.g. 0xFF00FF00 as '=0xFF00FF00' |
| `cancellable` | Cancellable (Android 13-) | true/false (stored as 1/0) or '=expr' |
| `ongoing` | Ongoing | one of: `0` No, `1` Yes, `2` Yes, promoted (Android 16+) |
| `visibility` | Visibility (Android 5+) | one of: `-1` Secret, `0` Private, `1` Public |
| `category` | Category (Android 5+) | one of: `alarm` Alarm, `call` Call, `email` E-mail, `err` Error, `event` Event, `msg` Message, `progress` Progress, `promo` Promo, `recommendation` Recommendation, `service` Service, `social` Social, `status` Status, `transport` Transport, `reminder` Reminder (Android 6+) |
| `groupKey` | Group key (Android 4.4+) | text, number or '=expr' |
| `channelId` | Channel | text, number or '=expr' |
| `progress` | Progress bar | text, number or '=expr' |
| `when` | When timestamp | time in seconds since epoch ('=Now', '=date(...)')  |
| `varKey` | Notification id | variable name (bare word) — output (output) |
| `varInterfaceUri` | Interface URI | variable name (bare word) — output (output) |

#### Template

```yaml
- id: notification_show
  block: NotificationShow
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 0  # Proceed — 0=Immediately, 1=When dismissed, 2=When clicked
  title:  # Title — text, number or '=expr'
  message:  # Message — text, number or '=expr'
  shortCriticalText:  # Short critical text (Android 16+) — text, number or '=expr'
  pictureUri:  # Picture URI (Android 4.1+) — text, number or '=expr'
  personUri:  # Person URI (Android 5+) — text, number or '=expr'
  smallIconUri:  # Small icon — text, number or '=expr'
  largeIconUri:  # Large icon — text, number or '=expr'
  primaryLayoutXml:  # Collapsed layout XML — text, number or '=expr'
  bigLayoutXml:  # Expanded layout XML (Android 7+) — text, number or '=expr'
  headsUpLayoutXml:  # Heads-up layout XML (Android 7+) — text, number or '=expr'
  color:  # Accent color (Android 5+) — ARGB color number, e.g. 0xFF00FF00 as '=0xFF00FF00'
  cancellable:  # Cancellable (Android 13-) — true/false (stored as 1/0) or '=expr'
  ongoing:  # Ongoing — 0=No, 1=Yes, 2=Yes, promoted (Android 16+)
  visibility:  # Visibility (Android 5+) — -1=Secret, 0=Private, 1=Public
  category:  # Category (Android 5+) — alarm=Alarm, call=Call, email=E-mail, err=Error, event=Event, msg=Message, …
  groupKey:  # Group key (Android 4.4+) — text, number or '=expr'
  channelId:  # Channel — text, number or '=expr'
  progress:  # Progress bar — text, number or '=expr'
  when:  # When timestamp — time in seconds since epoch ('=Now', '=date(...)') 
  varKey:  # Notification id — variable name (bare word) — output
  varInterfaceUri:  # Interface URI — variable name (bare word) — output
```

### NotificationSnooze

**Notification snooze** — Snooze a status bar notification.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/notification_snooze.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `key` | Notification id | text, number or '=expr' |
| `duration` | Duration | number of seconds or '=expr' |

#### Template

```yaml
- id: notification_snooze
  block: NotificationSnooze
  onComplete: <next block id>  # OK — next block after this action
  key:  # Notification id — text, number or '=expr'
  duration:  # Duration — number of seconds or '=expr'
```

### PasswordFailed

**Login failed?** — Awaits a failed or successful password unlock.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/password_failed.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `varAttempts` | Number of failed attempts | variable name (bare word) — output (output) |

#### Template

```yaml
- id: password_failed
  block: PasswordFailed
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  varAttempts:  # Number of failed attempts — variable name (bare word) — output
```

### ProcessText

**Process text selection** — Await text selected within another app.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/process_text.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `onExpectResult` | where execution continues when a result is expected | arrow: id/label of the next block |
| `title` | Title | text, number or '=expr' |
| `varSelectedText` | Selected text | variable name (bare word) — output (output) |

#### Template

```yaml
- id: process_text
  block: ProcessText
  onComplete: <next block id>  # OK — next block after this action
  onExpectResult: <next block id>  # where execution continues when a result is expected
  title:  # Title — text, number or '=expr'
  varSelectedText:  # Selected text — variable name (bare word) — output
```

### ProcessTextResult

**Process text set** — Replace selected text within another app.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/process_text_result.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `replacementText` | Replacement text | text, number or '=expr' |

#### Template

```yaml
- id: process_text_result
  block: ProcessTextResult
  onComplete: <next block id>  # OK — next block after this action
  replacementText:  # Replacement text — text, number or '=expr'
```

### QuickSettingsTileShow

**Quick Settings tile show** — Show a Quick Settings tile.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/quick_settings_tile_show.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `label` | Label | text, number or '=expr' |
| `iconUri` | Icon | text, number or '=expr' |
| `subtitle` | Subtitle (Android 10+) | text, number or '=expr' |
| `active` | State | true/false (stored as 1/0) or '=expr' |
| `flags` | Flags (Android 7+) | one of: `0x1` Collapse panel, `0x2` Unlock prompt |
| `varFlags` | Flags | variable name (bare word) — output (output) |

#### Template

```yaml
- id: quick_settings_tile_show
  block: QuickSettingsTileShow
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  label:  # Label — text, number or '=expr'
  iconUri:  # Icon — text, number or '=expr'
  subtitle:  # Subtitle (Android 10+) — text, number or '=expr'
  active:  # State — true/false (stored as 1/0) or '=expr'
  flags:  # Flags (Android 7+) — 0x1=Collapse panel, 0x2=Unlock prompt
  varFlags:  # Flags — variable name (bare word) — output
```

### ScreenLockSetState

**Screen lock set state** — Temporarily disable or reenable the screen lock (keyguard).  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/screen_lock_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Screen lock | one of: `0` Disable, `1` Re-enable |
| `secure` | Secure (privileged service required) | true/false |

#### Template

```yaml
- id: screen_lock_set_state
  block: ScreenLockSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # Screen lock — 0=Disable, 1=Re-enable
  secure:  # Secure (privileged service required) — true/false
```

### ScreenOrientation

**Screen orientation?** — Check screen orientation.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/screen_orientation.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `orientation` | Orientation | one of: `1` Portrait, `2` Landscape |

#### Template

```yaml
- id: screen_orientation
  block: ScreenOrientation
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  orientation:  # Orientation — 1=Portrait, 2=Landscape
```

### ScreenOrientationSet

**Screen orientation set** — Force screen orientation.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/screen_orientation_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `orientation` | Orientation | one of: `-1` Unspecified, `0` Landscape, `1` Portrait, `2` User, `4` Sensor, `5` No sensor, `6` Sensor landscape, `7` Sensor portrait, `8` Reverse landscape, `9` Reverse portrait, `10` Full sensor, `11` User landscape (Android 4.3+), `12` User portrait (Android 4.3+), `13` Full user (Android 4.3+) |

#### Template

```yaml
- id: screen_orientation_set
  block: ScreenOrientationSet
  onComplete: <next block id>  # OK — next block after this action
  orientation:  # Orientation — -1=Unspecified, 0=Landscape, 1=Portrait, 2=User, 4=Sensor, 5=No sensor, …
```

### SoftwareKeyboardVisible

**Software keyboard visible?** — Check if the software keyboard is visible on screen.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/software_keyboard_visible.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |

#### Template

```yaml
- id: software_keyboard_visible
  block: SoftwareKeyboardVisible
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
```

### SplitScreenModeEnabled

**Split-screen mode enabled?** — Check if UI is in split-screen mode.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/split_screen_mode_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |

#### Template

```yaml
- id: split_screen_mode_enabled
  block: SplitScreenModeEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
```

### ToastPosted

**Toast posted** — Await posted “toast” message.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/toast_posted.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `message` | Message | text, number or '=expr' |
| `varPackageName` | Posted package | variable name (bare word) — output (output) |
| `varMessage` | Message | variable name (bare word) — output (output) |

#### Template

```yaml
- id: toast_posted
  block: ToastPosted
  onComplete: <next block id>  # OK — next block after this action
  packageName:  # Package — app package name text, e.g. com.android.chrome
  message:  # Message — text, number or '=expr'
  varPackageName:  # Posted package — variable name (bare word) — output
  varMessage:  # Message — variable name (bare word) — output
```

### ToastShow

**Toast show** — Briefly show a “toast” message on screen.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/toast_show.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When shown (Android 11+), `2` When hidden (Android 11+); app default `0` |
| `message` | Message | text, number or '=expr' |
| `duration` | Duration | one of: `2` Short, `3.5` Long |

#### Template

```yaml
- id: toast_show
  block: ToastShow
  onComplete: <next block id>  # OK — next block after this action
  continuity: 0  # Proceed — 0=Immediately, 1=When shown (Android 11+), 2=When hidden (Android 11+)
  message:  # Message — text, number or '=expr'
  duration:  # Duration — 2=Short, 3.5=Long
```

### WallpaperCreated

**Wallpaper created** — A new wallpaper interface has been created.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wallpaper_created.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `varInterfaceUri` | Interface URI | variable name (bare word) — output (output) |
| `varFeatures` | Flags | variable name (bare word) — output (output) |

#### Template

```yaml
- id: wallpaper_created
  block: WallpaperCreated
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  varInterfaceUri:  # Interface URI — variable name (bare word) — output
  varFeatures:  # Flags — variable name (bare word) — output
```

### WallpaperSetup

**Wallpaper setup** — User has chosen a wallpaper interface.  
Group: Interface · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wallpaper_setup.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `title` | Title | text, number or '=expr' |
| `interactive` | Interactive | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: wallpaper_setup
  block: WallpaperSetup
  onComplete: <next block id>  # OK — next block after this action
  title:  # Title — text, number or '=expr'
  interactive:  # Interactive — true/false (stored as 1/0) or '=expr'
```

### WiredHeadset

**Wired headset plugged?** — Check if a wired headset plugged in.  
Group: Interface · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wired_headset.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `ignoreHeadphone` | Microphone | true/false (stored as 1/0) or '=expr' |
| `varDisplayName` | Display name | variable name (bare word) — output (output) |

#### Template

```yaml
- id: wired_headset
  block: WiredHeadset
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  ignoreHeadphone:  # Microphone — true/false (stored as 1/0) or '=expr'
  varDisplayName:  # Display name — variable name (bare word) — output
```

## Apps

### ActivityStart

**App start** — Start an app activity.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/activity_start.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `className` | Activity class | text, number or '=expr' |
| `action` | Action | one of: `android.intent.action.ALL_APPS` All apps, `android.intent.action.ANSWER` Answer, `android.intent.action.APP_ERROR` App error, `android.intent.action.ASSIST` Assist, `android.intent.action.ATTACH_DATA` Attach data, `android.intent.action.AUTO_REVOKE_PERMISSIONS` Auto revoke permissions (Android 11+), `android.intent.action.BUG_REPORT` Bug report, `android.intent.action.CHOOSER` Chooser, `android.intent.action.CREATE_DOCUMENT` Create document (Android 4.4+), `android.intent.action.CREATE_REMINDER` Create reminder (Android 11+), `android.intent.action.CREATE_SHORTCUT` Create shortcut, `android.intent.action.DEFINE` Define (Android 10+), `android.intent.action.DELETE` Delete, `android.intent.action.DIAL` Dial, `android.intent.action.EDIT` Edit, `android.intent.action.GET_CONTENT` Get content, `android.intent.action.INSERT` Insert, `android.intent.action.INSERT_OR_EDIT` Insert or edit, `android.intent.action.INSTALL_PACKAGE` Install package, `com.llamalab.automate.intent.action.INSTALL_PACKAGE` Install package workaround, `android.intent.action.MAIN` Main, `android.intent.action.MANAGE_NETWORK_USAGE` Manage network usage, `android.intent.action.OPEN_DOCUMENT` Open document (Android 4.4.+), `android.intent.action.OPEN_DOCUMENT_TREE` Open document tree (Android 5+), `android.intent.action.PASTE` Paste, `android.intent.action.PICK` Pick, `android.intent.action.PICK_ACTIVITY` Pick activity, `android.intent.action.POWER_USAGE_SUMMARY` Power usage summary, `android.intent.action.QUICK_VIEW` Quick view (Android 7+), `android.intent.action.RUN` Run, `android.intent.action.SAFETY_CENTER` Safety center (Android 13+), `android.intent.action.SEARCH` Search, `android.intent.action.SEARCH_LONG_PRESS` Search long press, `android.intent.action.SEND` Send, `android.intent.action.SENDTO` Send to, `android.intent.action.SEND_MULTIPLE` Send multiple, `android.intent.action.SET_WALLPAPER` Set wallpaper, `android.intent.action.SHOW_APP_INFO` Show app info (Android 7+), `android.intent.action.SHOW_WORK_APPS` Show work apps (Android 13+), `android.intent.action.SYNC` Sync, `android.intent.action.SYSTEM_TUTORIAL` System tutorial, `android.intent.action.TRANSLATE` Translate (Android 10+), `android.intent.action.UNINSTALL_PACKAGE` Uninstall package, `android.intent.action.VIEW` View, `android.intent.action.VIEW_LOCUS` View locus (Android 11+), `android.intent.action.VOICE_COMMAND` Voice command, `android.intent.action.WEB_SEARCH` Web search, `android.settings.ACCESSIBILITY_SETTINGS` Accessibility settings, `android.settings.ADD_ACCOUNT_SETTINGS` Add account settings, `android.settings.ADVANCED_MEMORY_PROTECTION_SETTINGS` Advanced_memory protection settings (Android 14+), `android.settings.AIRPLANE_MODE_SETTINGS` Airplane mode settings, `android.settings.ALL_APPS_NOTIFICATION_SETTINGS` All apps notification settings (Android 13+), `android.settings.APN_SETTINGS` APN settings, `android.settings.APPLICATION_DETAILS_SETTINGS` Application details settings, `android.settings.APPLICATION_DEVELOPMENT_SETTINGS` Application development settings, `android.settings.APPLICATION_SETTINGS` Application settings, `android.settings.APP_LOCALE_SETTINGS` App locale settings (Android 13+), `android.settings.APP_NOTIFICATION_BUBBLE_SETTINGS` App notification bubble settings (Android 10+), `android.settings.APP_NOTIFICATION_SETTINGS` App notification settings (Android 8+), `android.settings.APP_OPEN_BY_DEFAULT_SETTINGS` App open by default settings (Android 12+), `android.settings.APP_SEARCH_SETTINGS` App search settings (Android 10+), `android.settings.action.APP_USAGE_SETTINGS` App usage settings (Android 10+), `android.settings.AUTO_ROTATE_SETTINGS` Auto rotate settings (Android 12+), `android.settings.BATTERY_SAVER_SETTINGS` Battery saver settings (Android 5.1+), `android.settings.BIOMETRIC_ENROLL` Biometric enroll (Android 11+), `android.settings.BLUETOOTH_SETTINGS` Bluetooth settings, `android.settings.CAPTIONING_SETTINGS` Captioning settings (Android 4.4+), `android.settings.CAST_SETTINGS` Cast settings (Android 5+), `android.settings.CHANNEL_NOTIFICATION_SETTINGS` Channel notification settings (Android 8+), `android.settings.ACTION_CONDITION_PROVIDER_SETTINGS` Condition provider settings (Android 11+), `android.settings.DATA_ROAMING_SETTINGS` Data roaming settings, `android.settings.DATE_SETTINGS` Date settings, `android.settings.DEVICE_INFO_SETTINGS` Device info settings, `android.settings.DISPLAY_SETTINGS` Display settings, `android.settings.DREAM_SETTINGS` Dream settings (Android 4.3+), `android.settings.HARD_KEYBOARD_SETTINGS` Hard keyboard setting (Android 7+), `android.settings.HOME_SETTINGS` Home settings (Android 4.4+), `android.settings.IGNORE_BACKGROUND_DATA_RESTRICTIONS_SETTINGS` Ignore background data restrictions settings (Android 7+), `android.settings.IGNORE_BATTERY_OPTIMIZATION_SETTINGS` Ignore battery optimization settings (Android 6+), `android.settings.INPUT_METHOD_SETTINGS` Input method settings, `android.settings.INPUT_METHOD_SUBTYPE_SETTINGS` Input method subtype settings, `android.settings.INTERNAL_STORAGE_SETTINGS` Internal storage settings, `android.settings.LOCALE_SETTINGS` Locale settings, `android.settings.LOCATION_SOURCE_SETTINGS` Location source settings, `android.settings.MANAGE_ALL_APPLICATIONS_SETTINGS` Manage all applications settings, `android.settings.MANAGE_ALL_FILES_ACCESS_PERMISSION` Manage all files access permission (Android 11+), `android.settings.MANAGE_ALL_SIM_PROFILES_SETTINGS` Manage all SIM profiles settings (Android 12+), `android.settings.MANAGE_APPLICATIONS_SETTINGS` Manage applications settings, `android.settings.MANAGE_APP_ALL_FILES_ACCESS_PERMISSION` Manage app all files access permission (Android 11+), `android.settings.MANAGE_APP_USE_FULL_SCREEN_INTENT` Manage app use full screen intent (Android 14+), `android.settings.MANAGE_DEFAULT_APPS_SETTINGS` Manage default apps settings (Android 7+), `android.settings.action.MANAGE_OVERLAY_PERMISSION` Manage overlay permission (Android 6+), `android.settings.MANAGE_SUPERVISOR_RESTRICTED_SETTING` Manage supervisor restricted setting (Android 13+), `android.settings.MANAGE_UNKNOWN_APP_SOURCES` Manage unknown app sources (Android 8+), `android.settings.action.MANAGE_WRITE_SETTINGS` Manage write settings (Android 6+), `android.settings.MEMORY_CARD_SETTINGS` Memory card settings, `android.settings.NETWORK_OPERATOR_SETTINGS` Network operator settings, `android.settings.NFCSHARING_SETTINGS` NFC Sharing settings, `android.settings.NFC_PAYMENT_SETTINGS` NFC payment settings (Android 4.4+), `android.settings.NFC_SETTINGS` NFC settings (Android 4.1+), `android.settings.NIGHT_DISPLAY_SETTINGS` Night display settings (Android 8+), `android.settings.NOTIFICATION_ASSISTANT_SETTINGS` Notification assistant settings (Android 10+), `android.settings.NOTIFICATION_LISTENER_DETAIL_SETTINGS` Notification listener detail settings (Android 11+), `android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS` Notification listener settings (Android 5.1+), `android.settings.NOTIFICATION_POLICY_ACCESS_SETTINGS` Notification policy access settings (Android 6+), `android.settings.ACTION_PRINT_SETTINGS` Print settings (Android 4.4+), `android.settings.PRIVACY_SETTINGS` Privacy settings, `android.settings.PROCESS_WIFI_EASY_CONNECT_URI` Process Wi-Fi Easy Connect URI (Android 10+), `android.settings.QUICK_ACCESS_WALLET_SETTINGS` Quick Access Wallet settings (Android 11+), `android.settings.QUICK_LAUNCH_SETTINGS` Quick launch settings, `android.settings.REGIONAL_PREFERENCES_SETTINGS` Regional preferences settings (Android 14+), `android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` Request ignore battery optimizations (Android 6+), `android.settings.REQUEST_MANAGE_MEDIA` Request manage media (Android 12+), `android.settings.REQUEST_SCHEDULE_EXACT_ALARM` Request schedule exact alarm (Android 12+), `android.settings.REQUEST_SET_AUTOFILL_SERVICE` Request set Autofill service (Android 8+), `android.search.action.SEARCH_SETTINGS` Search settings, `android.settings.SECURITY_SETTINGS` Security settings, `android.settings.SETTINGS` Settings, `android.settings.SHOW_REGULATORY_INFO` Show regulatory info (Android 4.4+), `android.settings.SHOW_WORK_POLICY_INFO` Show Work Policy info (Android 11+), `android.settings.SOUND_SETTINGS` Sound settings, `android.settings.SYNC_SETTINGS` Sync settings, `android.settings.USAGE_ACCESS_SETTINGS` Usage access settings (Android 4.4+), `android.settings.USER_DICTIONARY_SETTINGS` User dictionary settings, `android.settings.VOICE_INPUT_SETTINGS` Voice input settings (Android 4.4+), `android.settings.VPN_SETTINGS` VPN settings (Android 7+), `android.settings.VR_LISTENER_SETTINGS` VR listener settings (Android 7+), `android.settings.WEBVIEW_SETTINGS` WebView settings (Android 7+), `android.settings.WIFI_ADD_NETWORKS` Wi-Fi add networks (Android 11+), `android.settings.WIFI_IP_SETTINGS` Wi-Fi IP settings, `android.settings.WIFI_SETTINGS` Wi-Fi settings, `android.settings.WIRELESS_SETTINGS` Wireless settings, `android.settings.ZEN_MODE_PRIORITY_SETTINGS` Zen mode priority settings (Android 8+), `android.intent.action.DISMISS_ALARM` Dismiss alarm (Android 6+), `android.intent.action.DISMISS_TIMER` Dismiss timer (Android 9+), `android.intent.action.SET_ALARM` Set alarm, `android.intent.action.SET_TIMER` Set timer (Android 4.4+), `android.intent.action.SHOW_ALARMS` Show alarms (Android 4.4+), `android.intent.action.SHOW_TIMERS` Show timers (Android 8+), `android.intent.action.SNOOZE_ALARM` Snooze alarm (Android 6+), `android.bluetooth.adapter.action.REQUEST_ENABLE` Bluetooth request enable, `android.bluetooth.adapter.action.REQUEST_DISCOVERABLE` Bluetooth request discoverable, `android.intent.action.MEDIA_SEARCH` Media search, `android.media.action.IMAGE_CAPTURE` Image capture, `android.media.action.IMAGE_CAPTURE_SECURE` Image capture secure (Android 4.2+), `android.media.action.MEDIA_PLAY_FROM_SEARCH` Media play from search, `android.media.action.STILL_IMAGE_CAMERA` Still image camera, `android.media.action.STILL_IMAGE_CAMERA_SECURE` Still image camera secure (Android 4.2+), `android.media.action.TEXT_OPEN_FROM_SEARCH` Text open from search (Android 4.2+), `android.media.action.VIDEO_CAMERA` Video camera, `android.media.action.VIDEO_CAPTURE` Video capture, `android.media.action.VIDEO_PLAY_FROM_SEARCH` Video play from search (Android 4.2+), `android.provider.action.REVIEW` Review (Android 10+), `android.provider.action.REVIEW_SECURE` Review secure (Android 10+), `android.provider.MediaStore.RECORD_SOUND` Record sound, `android.os.storage.action.CLEAR_APP_CACHE` Clear app cache (Android 11+), `android.os.storage.action.MANAGE_STORAGE` Manage storage (Android 7.1+), `android.service.wallpaper.CHANGE_LIVE_WALLPAPER` Change live wallpaper (Android 4.1+), `android.service.wallpaper.CROP_AND_SET_WALLPAPER` Crop and set wallpaper (Android 4.4+), `android.service.wallpaper.LIVE_WALLPAPER_CHOOSER` Live wallpaper chooser, `android.net.wifi.PICK_WIFI_NETWORK` Pick Wi-Fi network, `android.net.wifi.action.REQUEST_SCAN_ALWAYS_AVAILABLE` Request scan always available (Android 4.3+) |
| `uri` | Data URI | text, number or '=expr' |
| `mimeType` | MIME type | text, number or '=expr' |
| `categories` | Category | one of: `android.intent.category.ACCESSIBILITY_SHORTCUT_TARGET` Accessibility shortcut target (Android 11+), `android.intent.category.ALTERNATIVE` Alternative, `android.intent.category.APP_BROWSER` App browser (Android 4.0.3+), `android.intent.category.APP_CALCULATOR` App calculator (Android 4.0.3+), `android.intent.category.APP_CALENDAR` App calendar (Android 4.0.3+), `android.intent.category.APP_CONTACTS` App contacts (Android 4.0.3+), `android.intent.category.APP_EMAIL` App e-mail, `android.intent.category.APP_FILES` App files (Android 10+), `android.intent.category.APP_GALLERY` App gallery (Android 4.0.3+), `android.intent.category.APP_MAPS` App maps (Android 4.0.3+), `android.intent.category.APP_MARKET` App market, `android.intent.category.APP_MESSAGING` App messaging (Android 4.0.3+), `android.intent.category.APP_MUSIC` App music (Android 4.0.3+), `android.intent.category.BROWSABLE` Browsable, `android.intent.category.CAR_DOCK` Car dock, `android.intent.category.CAR_MODE` Car mode, `android.intent.category.DEFAULT` Default, `android.intent.category.DESK_DOCK` Desk dock, `android.intent.category.DEVELOPMENT_PREFERENCE` Development preference, `android.intent.category.EMBED` Embed, `android.intent.category.FRAMEWORK_INSTRUMENTATION_TEST` Framework instrumentation test, `android.intent.category.HE_DESK_DOCK` Desk mode (high-end), `android.intent.category.HOME` Home, `android.intent.category.INFO` Info, `android.intent.category.LAUNCHER` Launcher, `android.intent.category.LEANBACK_LAUNCHER` Leanback launcher (Android 5+), `android.intent.category.LE_DESK_DOCK` Desk dock (low-end), `android.intent.category.MONKEY` Monkey, `android.intent.category.OPENABLE` Openable, `android.intent.category.PREFERENCE` Preference, `android.intent.category.SAMPLE_CODE` Sample code, `android.intent.category.SECONDARY_HOME` Secondary home (Android 10+), `android.intent.category.SELECTED_ALTERNATIVE` Selected alternative, `android.intent.category.TAB` Tab, `android.intent.category.TEST` Test, `android.intent.category.TYPED_OPENABLE` Typed open (Android 8+), `android.intent.category.UNIT_TEST` Unit test, `android.intent.category.VOICE` Voice (Android 6+), `android.intent.category.VR_HOME` VR home (Android 8+) |
| `extras` | Extras | text, number or '=expr' |
| `flags` | Flags | one of: `0x1` Grant URI read permission, `0x2` Grant URI write permission, `0x4` From background, `0x10` Exclude stopped packages, `0x40` Grant persistent URI permission (Android 4.4+), `0x80` Grant prefix URI permission (Android 5+), `0x200` Require default (Android 11+), `0x400` Require non-browser (Android 11+), `0x1000` Launch adjacent (Android 7+), `0x2000` Retain in recents (Android 5+), `0x4000` Task on home, `0x8000` Clear task, `0x10000` No animation, `0x20000` Reorder to front, `0x80000` New document (Android 5+), `0x200000` Reset task if needed, `0x800000` Exclude from recents, `0x4000000` Clear top, `0x8000000` Multiple task, `0x20000000` Single top, `0x40000000` No history |
| `activityOptions` | Launch options (Android 4.1+) | text, number or '=expr' |
| `chooser` | Chooser | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: activity_start
  block: ActivityStart
  onComplete: <next block id>  # OK — next block after this action
  packageName:  # Package — app package name text, e.g. com.android.chrome
  className:  # Activity class — text, number or '=expr'
  action:  # Action — android.intent.action.ALL_APPS=All apps, android.intent.action.ANSWER=Answer, android.intent.action.APP_ERROR=App error, android.intent.action.ASSIST=Assist, android.intent.action.ATTACH_DATA=Attach data, android.intent.action.AUTO_REVOKE_PERMISSIONS=Auto revoke permissions (Android 11+), …
  uri:  # Data URI — text, number or '=expr'
  mimeType:  # MIME type — text, number or '=expr'
  categories:  # Category — android.intent.category.ACCESSIBILITY_SHORTCUT_TARGET=Accessibility shortcut target (Android 11+), android.intent.category.ALTERNATIVE=Alternative, android.intent.category.APP_BROWSER=App browser (Android 4.0.3+), android.intent.category.APP_CALCULATOR=App calculator (Android 4.0.3+), android.intent.category.APP_CALENDAR=App calendar (Android 4.0.3+), android.intent.category.APP_CONTACTS=App contacts (Android 4.0.3+), …
  extras:  # Extras — text, number or '=expr'
  flags:  # Flags — 0x1=Grant URI read permission, 0x2=Grant URI write permission, 0x4=From background, 0x10=Exclude stopped packages, 0x40=Grant persistent URI permission (Android 4.4+), 0x80=Grant prefix URI permission (Android 5+), …
  activityOptions:  # Launch options (Android 4.1+) — text, number or '=expr'
  chooser:  # Chooser — true/false (stored as 1/0) or '=expr'
```

### ActivityStartResult

**App decision?** — Start an app activity and await result.  
Group: Apps · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/activity_start_result.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `className` | Activity class | text, number or '=expr' |
| `action` | Action | one of: `android.intent.action.ALL_APPS` All apps, `android.intent.action.ANSWER` Answer, `android.intent.action.APP_ERROR` App error, `android.intent.action.ASSIST` Assist, `android.intent.action.ATTACH_DATA` Attach data, `android.intent.action.AUTO_REVOKE_PERMISSIONS` Auto revoke permissions (Android 11+), `android.intent.action.BUG_REPORT` Bug report, `android.intent.action.CHOOSER` Chooser, `android.intent.action.CREATE_DOCUMENT` Create document (Android 4.4+), `android.intent.action.CREATE_REMINDER` Create reminder (Android 11+), `android.intent.action.CREATE_SHORTCUT` Create shortcut, `android.intent.action.DEFINE` Define (Android 10+), `android.intent.action.DELETE` Delete, `android.intent.action.DIAL` Dial, `android.intent.action.EDIT` Edit, `android.intent.action.GET_CONTENT` Get content, `android.intent.action.INSERT` Insert, `android.intent.action.INSERT_OR_EDIT` Insert or edit, `android.intent.action.INSTALL_PACKAGE` Install package, `com.llamalab.automate.intent.action.INSTALL_PACKAGE` Install package workaround, `android.intent.action.MAIN` Main, `android.intent.action.MANAGE_NETWORK_USAGE` Manage network usage, `android.intent.action.OPEN_DOCUMENT` Open document (Android 4.4.+), `android.intent.action.OPEN_DOCUMENT_TREE` Open document tree (Android 5+), `android.intent.action.PASTE` Paste, `android.intent.action.PICK` Pick, `android.intent.action.PICK_ACTIVITY` Pick activity, `android.intent.action.POWER_USAGE_SUMMARY` Power usage summary, `android.intent.action.QUICK_VIEW` Quick view (Android 7+), `android.intent.action.RUN` Run, `android.intent.action.SAFETY_CENTER` Safety center (Android 13+), `android.intent.action.SEARCH` Search, `android.intent.action.SEARCH_LONG_PRESS` Search long press, `android.intent.action.SEND` Send, `android.intent.action.SENDTO` Send to, `android.intent.action.SEND_MULTIPLE` Send multiple, `android.intent.action.SET_WALLPAPER` Set wallpaper, `android.intent.action.SHOW_APP_INFO` Show app info (Android 7+), `android.intent.action.SHOW_WORK_APPS` Show work apps (Android 13+), `android.intent.action.SYNC` Sync, `android.intent.action.SYSTEM_TUTORIAL` System tutorial, `android.intent.action.TRANSLATE` Translate (Android 10+), `android.intent.action.UNINSTALL_PACKAGE` Uninstall package, `android.intent.action.VIEW` View, `android.intent.action.VIEW_LOCUS` View locus (Android 11+), `android.intent.action.VOICE_COMMAND` Voice command, `android.intent.action.WEB_SEARCH` Web search, `android.settings.ACCESSIBILITY_SETTINGS` Accessibility settings, `android.settings.ADD_ACCOUNT_SETTINGS` Add account settings, `android.settings.ADVANCED_MEMORY_PROTECTION_SETTINGS` Advanced_memory protection settings (Android 14+), `android.settings.AIRPLANE_MODE_SETTINGS` Airplane mode settings, `android.settings.ALL_APPS_NOTIFICATION_SETTINGS` All apps notification settings (Android 13+), `android.settings.APN_SETTINGS` APN settings, `android.settings.APPLICATION_DETAILS_SETTINGS` Application details settings, `android.settings.APPLICATION_DEVELOPMENT_SETTINGS` Application development settings, `android.settings.APPLICATION_SETTINGS` Application settings, `android.settings.APP_LOCALE_SETTINGS` App locale settings (Android 13+), `android.settings.APP_NOTIFICATION_BUBBLE_SETTINGS` App notification bubble settings (Android 10+), `android.settings.APP_NOTIFICATION_SETTINGS` App notification settings (Android 8+), `android.settings.APP_OPEN_BY_DEFAULT_SETTINGS` App open by default settings (Android 12+), `android.settings.APP_SEARCH_SETTINGS` App search settings (Android 10+), `android.settings.action.APP_USAGE_SETTINGS` App usage settings (Android 10+), `android.settings.AUTO_ROTATE_SETTINGS` Auto rotate settings (Android 12+), `android.settings.BATTERY_SAVER_SETTINGS` Battery saver settings (Android 5.1+), `android.settings.BIOMETRIC_ENROLL` Biometric enroll (Android 11+), `android.settings.BLUETOOTH_SETTINGS` Bluetooth settings, `android.settings.CAPTIONING_SETTINGS` Captioning settings (Android 4.4+), `android.settings.CAST_SETTINGS` Cast settings (Android 5+), `android.settings.CHANNEL_NOTIFICATION_SETTINGS` Channel notification settings (Android 8+), `android.settings.ACTION_CONDITION_PROVIDER_SETTINGS` Condition provider settings (Android 11+), `android.settings.DATA_ROAMING_SETTINGS` Data roaming settings, `android.settings.DATE_SETTINGS` Date settings, `android.settings.DEVICE_INFO_SETTINGS` Device info settings, `android.settings.DISPLAY_SETTINGS` Display settings, `android.settings.DREAM_SETTINGS` Dream settings (Android 4.3+), `android.settings.HARD_KEYBOARD_SETTINGS` Hard keyboard setting (Android 7+), `android.settings.HOME_SETTINGS` Home settings (Android 4.4+), `android.settings.IGNORE_BACKGROUND_DATA_RESTRICTIONS_SETTINGS` Ignore background data restrictions settings (Android 7+), `android.settings.IGNORE_BATTERY_OPTIMIZATION_SETTINGS` Ignore battery optimization settings (Android 6+), `android.settings.INPUT_METHOD_SETTINGS` Input method settings, `android.settings.INPUT_METHOD_SUBTYPE_SETTINGS` Input method subtype settings, `android.settings.INTERNAL_STORAGE_SETTINGS` Internal storage settings, `android.settings.LOCALE_SETTINGS` Locale settings, `android.settings.LOCATION_SOURCE_SETTINGS` Location source settings, `android.settings.MANAGE_ALL_APPLICATIONS_SETTINGS` Manage all applications settings, `android.settings.MANAGE_ALL_FILES_ACCESS_PERMISSION` Manage all files access permission (Android 11+), `android.settings.MANAGE_ALL_SIM_PROFILES_SETTINGS` Manage all SIM profiles settings (Android 12+), `android.settings.MANAGE_APPLICATIONS_SETTINGS` Manage applications settings, `android.settings.MANAGE_APP_ALL_FILES_ACCESS_PERMISSION` Manage app all files access permission (Android 11+), `android.settings.MANAGE_APP_USE_FULL_SCREEN_INTENT` Manage app use full screen intent (Android 14+), `android.settings.MANAGE_DEFAULT_APPS_SETTINGS` Manage default apps settings (Android 7+), `android.settings.action.MANAGE_OVERLAY_PERMISSION` Manage overlay permission (Android 6+), `android.settings.MANAGE_SUPERVISOR_RESTRICTED_SETTING` Manage supervisor restricted setting (Android 13+), `android.settings.MANAGE_UNKNOWN_APP_SOURCES` Manage unknown app sources (Android 8+), `android.settings.action.MANAGE_WRITE_SETTINGS` Manage write settings (Android 6+), `android.settings.MEMORY_CARD_SETTINGS` Memory card settings, `android.settings.NETWORK_OPERATOR_SETTINGS` Network operator settings, `android.settings.NFCSHARING_SETTINGS` NFC Sharing settings, `android.settings.NFC_PAYMENT_SETTINGS` NFC payment settings (Android 4.4+), `android.settings.NFC_SETTINGS` NFC settings (Android 4.1+), `android.settings.NIGHT_DISPLAY_SETTINGS` Night display settings (Android 8+), `android.settings.NOTIFICATION_ASSISTANT_SETTINGS` Notification assistant settings (Android 10+), `android.settings.NOTIFICATION_LISTENER_DETAIL_SETTINGS` Notification listener detail settings (Android 11+), `android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS` Notification listener settings (Android 5.1+), `android.settings.NOTIFICATION_POLICY_ACCESS_SETTINGS` Notification policy access settings (Android 6+), `android.settings.ACTION_PRINT_SETTINGS` Print settings (Android 4.4+), `android.settings.PRIVACY_SETTINGS` Privacy settings, `android.settings.PROCESS_WIFI_EASY_CONNECT_URI` Process Wi-Fi Easy Connect URI (Android 10+), `android.settings.QUICK_ACCESS_WALLET_SETTINGS` Quick Access Wallet settings (Android 11+), `android.settings.QUICK_LAUNCH_SETTINGS` Quick launch settings, `android.settings.REGIONAL_PREFERENCES_SETTINGS` Regional preferences settings (Android 14+), `android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` Request ignore battery optimizations (Android 6+), `android.settings.REQUEST_MANAGE_MEDIA` Request manage media (Android 12+), `android.settings.REQUEST_SCHEDULE_EXACT_ALARM` Request schedule exact alarm (Android 12+), `android.settings.REQUEST_SET_AUTOFILL_SERVICE` Request set Autofill service (Android 8+), `android.search.action.SEARCH_SETTINGS` Search settings, `android.settings.SECURITY_SETTINGS` Security settings, `android.settings.SETTINGS` Settings, `android.settings.SHOW_REGULATORY_INFO` Show regulatory info (Android 4.4+), `android.settings.SHOW_WORK_POLICY_INFO` Show Work Policy info (Android 11+), `android.settings.SOUND_SETTINGS` Sound settings, `android.settings.SYNC_SETTINGS` Sync settings, `android.settings.USAGE_ACCESS_SETTINGS` Usage access settings (Android 4.4+), `android.settings.USER_DICTIONARY_SETTINGS` User dictionary settings, `android.settings.VOICE_INPUT_SETTINGS` Voice input settings (Android 4.4+), `android.settings.VPN_SETTINGS` VPN settings (Android 7+), `android.settings.VR_LISTENER_SETTINGS` VR listener settings (Android 7+), `android.settings.WEBVIEW_SETTINGS` WebView settings (Android 7+), `android.settings.WIFI_ADD_NETWORKS` Wi-Fi add networks (Android 11+), `android.settings.WIFI_IP_SETTINGS` Wi-Fi IP settings, `android.settings.WIFI_SETTINGS` Wi-Fi settings, `android.settings.WIRELESS_SETTINGS` Wireless settings, `android.settings.ZEN_MODE_PRIORITY_SETTINGS` Zen mode priority settings (Android 8+), `android.intent.action.DISMISS_ALARM` Dismiss alarm (Android 6+), `android.intent.action.DISMISS_TIMER` Dismiss timer (Android 9+), `android.intent.action.SET_ALARM` Set alarm, `android.intent.action.SET_TIMER` Set timer (Android 4.4+), `android.intent.action.SHOW_ALARMS` Show alarms (Android 4.4+), `android.intent.action.SHOW_TIMERS` Show timers (Android 8+), `android.intent.action.SNOOZE_ALARM` Snooze alarm (Android 6+), `android.bluetooth.adapter.action.REQUEST_ENABLE` Bluetooth request enable, `android.bluetooth.adapter.action.REQUEST_DISCOVERABLE` Bluetooth request discoverable, `android.intent.action.MEDIA_SEARCH` Media search, `android.media.action.IMAGE_CAPTURE` Image capture, `android.media.action.IMAGE_CAPTURE_SECURE` Image capture secure (Android 4.2+), `android.media.action.MEDIA_PLAY_FROM_SEARCH` Media play from search, `android.media.action.STILL_IMAGE_CAMERA` Still image camera, `android.media.action.STILL_IMAGE_CAMERA_SECURE` Still image camera secure (Android 4.2+), `android.media.action.TEXT_OPEN_FROM_SEARCH` Text open from search (Android 4.2+), `android.media.action.VIDEO_CAMERA` Video camera, `android.media.action.VIDEO_CAPTURE` Video capture, `android.media.action.VIDEO_PLAY_FROM_SEARCH` Video play from search (Android 4.2+), `android.provider.action.REVIEW` Review (Android 10+), `android.provider.action.REVIEW_SECURE` Review secure (Android 10+), `android.provider.MediaStore.RECORD_SOUND` Record sound, `android.os.storage.action.CLEAR_APP_CACHE` Clear app cache (Android 11+), `android.os.storage.action.MANAGE_STORAGE` Manage storage (Android 7.1+), `android.service.wallpaper.CHANGE_LIVE_WALLPAPER` Change live wallpaper (Android 4.1+), `android.service.wallpaper.CROP_AND_SET_WALLPAPER` Crop and set wallpaper (Android 4.4+), `android.service.wallpaper.LIVE_WALLPAPER_CHOOSER` Live wallpaper chooser, `android.net.wifi.PICK_WIFI_NETWORK` Pick Wi-Fi network, `android.net.wifi.action.REQUEST_SCAN_ALWAYS_AVAILABLE` Request scan always available (Android 4.3+) |
| `uri` | Data URI | text, number or '=expr' |
| `mimeType` | MIME type | text, number or '=expr' |
| `categories` | Category | one of: `android.intent.category.ACCESSIBILITY_SHORTCUT_TARGET` Accessibility shortcut target (Android 11+), `android.intent.category.ALTERNATIVE` Alternative, `android.intent.category.APP_BROWSER` App browser (Android 4.0.3+), `android.intent.category.APP_CALCULATOR` App calculator (Android 4.0.3+), `android.intent.category.APP_CALENDAR` App calendar (Android 4.0.3+), `android.intent.category.APP_CONTACTS` App contacts (Android 4.0.3+), `android.intent.category.APP_EMAIL` App e-mail, `android.intent.category.APP_FILES` App files (Android 10+), `android.intent.category.APP_GALLERY` App gallery (Android 4.0.3+), `android.intent.category.APP_MAPS` App maps (Android 4.0.3+), `android.intent.category.APP_MARKET` App market, `android.intent.category.APP_MESSAGING` App messaging (Android 4.0.3+), `android.intent.category.APP_MUSIC` App music (Android 4.0.3+), `android.intent.category.BROWSABLE` Browsable, `android.intent.category.CAR_DOCK` Car dock, `android.intent.category.CAR_MODE` Car mode, `android.intent.category.DEFAULT` Default, `android.intent.category.DESK_DOCK` Desk dock, `android.intent.category.DEVELOPMENT_PREFERENCE` Development preference, `android.intent.category.EMBED` Embed, `android.intent.category.FRAMEWORK_INSTRUMENTATION_TEST` Framework instrumentation test, `android.intent.category.HE_DESK_DOCK` Desk mode (high-end), `android.intent.category.HOME` Home, `android.intent.category.INFO` Info, `android.intent.category.LAUNCHER` Launcher, `android.intent.category.LEANBACK_LAUNCHER` Leanback launcher (Android 5+), `android.intent.category.LE_DESK_DOCK` Desk dock (low-end), `android.intent.category.MONKEY` Monkey, `android.intent.category.OPENABLE` Openable, `android.intent.category.PREFERENCE` Preference, `android.intent.category.SAMPLE_CODE` Sample code, `android.intent.category.SECONDARY_HOME` Secondary home (Android 10+), `android.intent.category.SELECTED_ALTERNATIVE` Selected alternative, `android.intent.category.TAB` Tab, `android.intent.category.TEST` Test, `android.intent.category.TYPED_OPENABLE` Typed open (Android 8+), `android.intent.category.UNIT_TEST` Unit test, `android.intent.category.VOICE` Voice (Android 6+), `android.intent.category.VR_HOME` VR home (Android 8+) |
| `extras` | Extras | any |
| `flags` | Flags | one of: `0x1` Grant URI read permission, `0x2` Grant URI write permission, `0x4` From background, `0x10` Exclude stopped packages, `0x40` Grant persistent URI permission (Android 4.4+), `0x80` Grant prefix URI permission (Android 5+), `0x200` Require default (Android 11+), `0x400` Require non-browser (Android 11+), `0x1000` Launch adjacent (Android 7+), `0x2000` Retain in recents (Android 5+), `0x4000` Task on home, `0x8000` Clear task, `0x10000` No animation, `0x20000` Reorder to front, `0x200000` Reset task if needed, `0x800000` Exclude from recents, `0x4000000` Clear top |
| `activityOptions` | Launch options (Android 4.1+) | text, number or '=expr' |
| `varResultUri` | Result URI | variable name (bare word) — output (output) |
| `varResultExtras` | Result extras dictionary | variable name (bare word) — output (output) |

#### Template

```yaml
- id: activity_start_result
  block: ActivityStartResult
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  packageName:  # Package — app package name text, e.g. com.android.chrome
  className:  # Activity class — text, number or '=expr'
  action:  # Action — android.intent.action.ALL_APPS=All apps, android.intent.action.ANSWER=Answer, android.intent.action.APP_ERROR=App error, android.intent.action.ASSIST=Assist, android.intent.action.ATTACH_DATA=Attach data, android.intent.action.AUTO_REVOKE_PERMISSIONS=Auto revoke permissions (Android 11+), …
  uri:  # Data URI — text, number or '=expr'
  mimeType:  # MIME type — text, number or '=expr'
  categories:  # Category — android.intent.category.ACCESSIBILITY_SHORTCUT_TARGET=Accessibility shortcut target (Android 11+), android.intent.category.ALTERNATIVE=Alternative, android.intent.category.APP_BROWSER=App browser (Android 4.0.3+), android.intent.category.APP_CALCULATOR=App calculator (Android 4.0.3+), android.intent.category.APP_CALENDAR=App calendar (Android 4.0.3+), android.intent.category.APP_CONTACTS=App contacts (Android 4.0.3+), …
  extras:  # Extras — any
  flags:  # Flags — 0x1=Grant URI read permission, 0x2=Grant URI write permission, 0x4=From background, 0x10=Exclude stopped packages, 0x40=Grant persistent URI permission (Android 4.4+), 0x80=Grant prefix URI permission (Android 5+), …
  activityOptions:  # Launch options (Android 4.1+) — text, number or '=expr'
  varResultUri:  # Result URI — variable name (bare word) — output
  varResultExtras:  # Result extras dictionary — variable name (bare word) — output
```

### ActivityStartVoice

**App start voice** — Start an app voice activity.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/activity_start_voice.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `className` | Activity class | text, number or '=expr' |
| `action` | Action | one of: `android.intent.action.ALL_APPS` All apps, `android.intent.action.ANSWER` Answer, `android.intent.action.APP_ERROR` App error, `android.intent.action.ASSIST` Assist, `android.intent.action.ATTACH_DATA` Attach data, `android.intent.action.AUTO_REVOKE_PERMISSIONS` Auto revoke permissions (Android 11+), `android.intent.action.BUG_REPORT` Bug report, `android.intent.action.CHOOSER` Chooser, `android.intent.action.CREATE_DOCUMENT` Create document (Android 4.4+), `android.intent.action.CREATE_REMINDER` Create reminder (Android 11+), `android.intent.action.CREATE_SHORTCUT` Create shortcut, `android.intent.action.DEFINE` Define (Android 10+), `android.intent.action.DELETE` Delete, `android.intent.action.DIAL` Dial, `android.intent.action.EDIT` Edit, `android.intent.action.GET_CONTENT` Get content, `android.intent.action.INSERT` Insert, `android.intent.action.INSERT_OR_EDIT` Insert or edit, `android.intent.action.INSTALL_PACKAGE` Install package, `com.llamalab.automate.intent.action.INSTALL_PACKAGE` Install package workaround, `android.intent.action.MAIN` Main, `android.intent.action.MANAGE_NETWORK_USAGE` Manage network usage, `android.intent.action.OPEN_DOCUMENT` Open document (Android 4.4.+), `android.intent.action.OPEN_DOCUMENT_TREE` Open document tree (Android 5+), `android.intent.action.PASTE` Paste, `android.intent.action.PICK` Pick, `android.intent.action.PICK_ACTIVITY` Pick activity, `android.intent.action.POWER_USAGE_SUMMARY` Power usage summary, `android.intent.action.QUICK_VIEW` Quick view (Android 7+), `android.intent.action.RUN` Run, `android.intent.action.SAFETY_CENTER` Safety center (Android 13+), `android.intent.action.SEARCH` Search, `android.intent.action.SEARCH_LONG_PRESS` Search long press, `android.intent.action.SEND` Send, `android.intent.action.SENDTO` Send to, `android.intent.action.SEND_MULTIPLE` Send multiple, `android.intent.action.SET_WALLPAPER` Set wallpaper, `android.intent.action.SHOW_APP_INFO` Show app info (Android 7+), `android.intent.action.SHOW_WORK_APPS` Show work apps (Android 13+), `android.intent.action.SYNC` Sync, `android.intent.action.SYSTEM_TUTORIAL` System tutorial, `android.intent.action.TRANSLATE` Translate (Android 10+), `android.intent.action.UNINSTALL_PACKAGE` Uninstall package, `android.intent.action.VIEW` View, `android.intent.action.VIEW_LOCUS` View locus (Android 11+), `android.intent.action.VOICE_COMMAND` Voice command, `android.intent.action.WEB_SEARCH` Web search, `android.settings.ACCESSIBILITY_SETTINGS` Accessibility settings, `android.settings.ADD_ACCOUNT_SETTINGS` Add account settings, `android.settings.ADVANCED_MEMORY_PROTECTION_SETTINGS` Advanced_memory protection settings (Android 14+), `android.settings.AIRPLANE_MODE_SETTINGS` Airplane mode settings, `android.settings.ALL_APPS_NOTIFICATION_SETTINGS` All apps notification settings (Android 13+), `android.settings.APN_SETTINGS` APN settings, `android.settings.APPLICATION_DETAILS_SETTINGS` Application details settings, `android.settings.APPLICATION_DEVELOPMENT_SETTINGS` Application development settings, `android.settings.APPLICATION_SETTINGS` Application settings, `android.settings.APP_LOCALE_SETTINGS` App locale settings (Android 13+), `android.settings.APP_NOTIFICATION_BUBBLE_SETTINGS` App notification bubble settings (Android 10+), `android.settings.APP_NOTIFICATION_SETTINGS` App notification settings (Android 8+), `android.settings.APP_OPEN_BY_DEFAULT_SETTINGS` App open by default settings (Android 12+), `android.settings.APP_SEARCH_SETTINGS` App search settings (Android 10+), `android.settings.action.APP_USAGE_SETTINGS` App usage settings (Android 10+), `android.settings.AUTO_ROTATE_SETTINGS` Auto rotate settings (Android 12+), `android.settings.BATTERY_SAVER_SETTINGS` Battery saver settings (Android 5.1+), `android.settings.BIOMETRIC_ENROLL` Biometric enroll (Android 11+), `android.settings.BLUETOOTH_SETTINGS` Bluetooth settings, `android.settings.CAPTIONING_SETTINGS` Captioning settings (Android 4.4+), `android.settings.CAST_SETTINGS` Cast settings (Android 5+), `android.settings.CHANNEL_NOTIFICATION_SETTINGS` Channel notification settings (Android 8+), `android.settings.ACTION_CONDITION_PROVIDER_SETTINGS` Condition provider settings (Android 11+), `android.settings.DATA_ROAMING_SETTINGS` Data roaming settings, `android.settings.DATE_SETTINGS` Date settings, `android.settings.DEVICE_INFO_SETTINGS` Device info settings, `android.settings.DISPLAY_SETTINGS` Display settings, `android.settings.DREAM_SETTINGS` Dream settings (Android 4.3+), `android.settings.HARD_KEYBOARD_SETTINGS` Hard keyboard setting (Android 7+), `android.settings.HOME_SETTINGS` Home settings (Android 4.4+), `android.settings.IGNORE_BACKGROUND_DATA_RESTRICTIONS_SETTINGS` Ignore background data restrictions settings (Android 7+), `android.settings.IGNORE_BATTERY_OPTIMIZATION_SETTINGS` Ignore battery optimization settings (Android 6+), `android.settings.INPUT_METHOD_SETTINGS` Input method settings, `android.settings.INPUT_METHOD_SUBTYPE_SETTINGS` Input method subtype settings, `android.settings.INTERNAL_STORAGE_SETTINGS` Internal storage settings, `android.settings.LOCALE_SETTINGS` Locale settings, `android.settings.LOCATION_SOURCE_SETTINGS` Location source settings, `android.settings.MANAGE_ALL_APPLICATIONS_SETTINGS` Manage all applications settings, `android.settings.MANAGE_ALL_FILES_ACCESS_PERMISSION` Manage all files access permission (Android 11+), `android.settings.MANAGE_ALL_SIM_PROFILES_SETTINGS` Manage all SIM profiles settings (Android 12+), `android.settings.MANAGE_APPLICATIONS_SETTINGS` Manage applications settings, `android.settings.MANAGE_APP_ALL_FILES_ACCESS_PERMISSION` Manage app all files access permission (Android 11+), `android.settings.MANAGE_APP_USE_FULL_SCREEN_INTENT` Manage app use full screen intent (Android 14+), `android.settings.MANAGE_DEFAULT_APPS_SETTINGS` Manage default apps settings (Android 7+), `android.settings.action.MANAGE_OVERLAY_PERMISSION` Manage overlay permission (Android 6+), `android.settings.MANAGE_SUPERVISOR_RESTRICTED_SETTING` Manage supervisor restricted setting (Android 13+), `android.settings.MANAGE_UNKNOWN_APP_SOURCES` Manage unknown app sources (Android 8+), `android.settings.action.MANAGE_WRITE_SETTINGS` Manage write settings (Android 6+), `android.settings.MEMORY_CARD_SETTINGS` Memory card settings, `android.settings.NETWORK_OPERATOR_SETTINGS` Network operator settings, `android.settings.NFCSHARING_SETTINGS` NFC Sharing settings, `android.settings.NFC_PAYMENT_SETTINGS` NFC payment settings (Android 4.4+), `android.settings.NFC_SETTINGS` NFC settings (Android 4.1+), `android.settings.NIGHT_DISPLAY_SETTINGS` Night display settings (Android 8+), `android.settings.NOTIFICATION_ASSISTANT_SETTINGS` Notification assistant settings (Android 10+), `android.settings.NOTIFICATION_LISTENER_DETAIL_SETTINGS` Notification listener detail settings (Android 11+), `android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS` Notification listener settings (Android 5.1+), `android.settings.NOTIFICATION_POLICY_ACCESS_SETTINGS` Notification policy access settings (Android 6+), `android.settings.ACTION_PRINT_SETTINGS` Print settings (Android 4.4+), `android.settings.PRIVACY_SETTINGS` Privacy settings, `android.settings.PROCESS_WIFI_EASY_CONNECT_URI` Process Wi-Fi Easy Connect URI (Android 10+), `android.settings.QUICK_ACCESS_WALLET_SETTINGS` Quick Access Wallet settings (Android 11+), `android.settings.QUICK_LAUNCH_SETTINGS` Quick launch settings, `android.settings.REGIONAL_PREFERENCES_SETTINGS` Regional preferences settings (Android 14+), `android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` Request ignore battery optimizations (Android 6+), `android.settings.REQUEST_MANAGE_MEDIA` Request manage media (Android 12+), `android.settings.REQUEST_SCHEDULE_EXACT_ALARM` Request schedule exact alarm (Android 12+), `android.settings.REQUEST_SET_AUTOFILL_SERVICE` Request set Autofill service (Android 8+), `android.search.action.SEARCH_SETTINGS` Search settings, `android.settings.SECURITY_SETTINGS` Security settings, `android.settings.SETTINGS` Settings, `android.settings.SHOW_REGULATORY_INFO` Show regulatory info (Android 4.4+), `android.settings.SHOW_WORK_POLICY_INFO` Show Work Policy info (Android 11+), `android.settings.SOUND_SETTINGS` Sound settings, `android.settings.SYNC_SETTINGS` Sync settings, `android.settings.USAGE_ACCESS_SETTINGS` Usage access settings (Android 4.4+), `android.settings.USER_DICTIONARY_SETTINGS` User dictionary settings, `android.settings.VOICE_INPUT_SETTINGS` Voice input settings (Android 4.4+), `android.settings.VPN_SETTINGS` VPN settings (Android 7+), `android.settings.VR_LISTENER_SETTINGS` VR listener settings (Android 7+), `android.settings.WEBVIEW_SETTINGS` WebView settings (Android 7+), `android.settings.WIFI_ADD_NETWORKS` Wi-Fi add networks (Android 11+), `android.settings.WIFI_IP_SETTINGS` Wi-Fi IP settings, `android.settings.WIFI_SETTINGS` Wi-Fi settings, `android.settings.WIRELESS_SETTINGS` Wireless settings, `android.settings.ZEN_MODE_PRIORITY_SETTINGS` Zen mode priority settings (Android 8+), `android.intent.action.DISMISS_ALARM` Dismiss alarm (Android 6+), `android.intent.action.DISMISS_TIMER` Dismiss timer (Android 9+), `android.intent.action.SET_ALARM` Set alarm, `android.intent.action.SET_TIMER` Set timer (Android 4.4+), `android.intent.action.SHOW_ALARMS` Show alarms (Android 4.4+), `android.intent.action.SHOW_TIMERS` Show timers (Android 8+), `android.intent.action.SNOOZE_ALARM` Snooze alarm (Android 6+), `android.bluetooth.adapter.action.REQUEST_ENABLE` Bluetooth request enable, `android.bluetooth.adapter.action.REQUEST_DISCOVERABLE` Bluetooth request discoverable, `android.intent.action.MEDIA_SEARCH` Media search, `android.media.action.IMAGE_CAPTURE` Image capture, `android.media.action.IMAGE_CAPTURE_SECURE` Image capture secure (Android 4.2+), `android.media.action.MEDIA_PLAY_FROM_SEARCH` Media play from search, `android.media.action.STILL_IMAGE_CAMERA` Still image camera, `android.media.action.STILL_IMAGE_CAMERA_SECURE` Still image camera secure (Android 4.2+), `android.media.action.TEXT_OPEN_FROM_SEARCH` Text open from search (Android 4.2+), `android.media.action.VIDEO_CAMERA` Video camera, `android.media.action.VIDEO_CAPTURE` Video capture, `android.media.action.VIDEO_PLAY_FROM_SEARCH` Video play from search (Android 4.2+), `android.provider.action.REVIEW` Review (Android 10+), `android.provider.action.REVIEW_SECURE` Review secure (Android 10+), `android.provider.MediaStore.RECORD_SOUND` Record sound, `android.os.storage.action.CLEAR_APP_CACHE` Clear app cache (Android 11+), `android.os.storage.action.MANAGE_STORAGE` Manage storage (Android 7.1+), `android.service.wallpaper.CHANGE_LIVE_WALLPAPER` Change live wallpaper (Android 4.1+), `android.service.wallpaper.CROP_AND_SET_WALLPAPER` Crop and set wallpaper (Android 4.4+), `android.service.wallpaper.LIVE_WALLPAPER_CHOOSER` Live wallpaper chooser, `android.net.wifi.PICK_WIFI_NETWORK` Pick Wi-Fi network, `android.net.wifi.action.REQUEST_SCAN_ALWAYS_AVAILABLE` Request scan always available (Android 4.3+) |
| `uri` | Data URI | text, number or '=expr' |
| `mimeType` | MIME type | text, number or '=expr' |
| `categories` | Category | one of: `android.intent.category.ACCESSIBILITY_SHORTCUT_TARGET` Accessibility shortcut target (Android 11+), `android.intent.category.ALTERNATIVE` Alternative, `android.intent.category.APP_BROWSER` App browser (Android 4.0.3+), `android.intent.category.APP_CALCULATOR` App calculator (Android 4.0.3+), `android.intent.category.APP_CALENDAR` App calendar (Android 4.0.3+), `android.intent.category.APP_CONTACTS` App contacts (Android 4.0.3+), `android.intent.category.APP_EMAIL` App e-mail, `android.intent.category.APP_FILES` App files (Android 10+), `android.intent.category.APP_GALLERY` App gallery (Android 4.0.3+), `android.intent.category.APP_MAPS` App maps (Android 4.0.3+), `android.intent.category.APP_MARKET` App market, `android.intent.category.APP_MESSAGING` App messaging (Android 4.0.3+), `android.intent.category.APP_MUSIC` App music (Android 4.0.3+), `android.intent.category.BROWSABLE` Browsable, `android.intent.category.CAR_DOCK` Car dock, `android.intent.category.CAR_MODE` Car mode, `android.intent.category.DEFAULT` Default, `android.intent.category.DESK_DOCK` Desk dock, `android.intent.category.DEVELOPMENT_PREFERENCE` Development preference, `android.intent.category.EMBED` Embed, `android.intent.category.FRAMEWORK_INSTRUMENTATION_TEST` Framework instrumentation test, `android.intent.category.HE_DESK_DOCK` Desk mode (high-end), `android.intent.category.HOME` Home, `android.intent.category.INFO` Info, `android.intent.category.LAUNCHER` Launcher, `android.intent.category.LEANBACK_LAUNCHER` Leanback launcher (Android 5+), `android.intent.category.LE_DESK_DOCK` Desk dock (low-end), `android.intent.category.MONKEY` Monkey, `android.intent.category.OPENABLE` Openable, `android.intent.category.PREFERENCE` Preference, `android.intent.category.SAMPLE_CODE` Sample code, `android.intent.category.SECONDARY_HOME` Secondary home (Android 10+), `android.intent.category.SELECTED_ALTERNATIVE` Selected alternative, `android.intent.category.TAB` Tab, `android.intent.category.TEST` Test, `android.intent.category.TYPED_OPENABLE` Typed open (Android 8+), `android.intent.category.UNIT_TEST` Unit test, `android.intent.category.VOICE` Voice (Android 6+), `android.intent.category.VR_HOME` VR home (Android 8+) |
| `extras` | Extras | text, number or '=expr' |
| `flags` | Flags | one of: `0x1` Grant URI read permission, `0x2` Grant URI write permission, `0x10` Exclude stopped packages, `0x40` Grant persistent URI permission (Android 4.4+), `0x80` Grant prefix URI permission (Android 5+), `0x200` Require default (Android 11+), `0x400` Require non-browser (Android 11+), `0x1000` Launch adjacent (Android 7+), `0x2000` Retain in recents (Android 5+), `0x4000` Task on home, `0x8000` Clear task, `0x10000` No animation, `0x20000` Reorder to front, `0x80000` New document (Android 5+), `0x200000` Reset task if needed, `0x800000` Exclude from recents, `0x4000000` Clear top, `0x20000000` Single top, `0x40000000` No history |

#### Template

```yaml
- id: activity_start_voice
  block: ActivityStartVoice
  onComplete: <next block id>  # OK — next block after this action
  packageName:  # Package — app package name text, e.g. com.android.chrome
  className:  # Activity class — text, number or '=expr'
  action:  # Action — android.intent.action.ALL_APPS=All apps, android.intent.action.ANSWER=Answer, android.intent.action.APP_ERROR=App error, android.intent.action.ASSIST=Assist, android.intent.action.ATTACH_DATA=Attach data, android.intent.action.AUTO_REVOKE_PERMISSIONS=Auto revoke permissions (Android 11+), …
  uri:  # Data URI — text, number or '=expr'
  mimeType:  # MIME type — text, number or '=expr'
  categories:  # Category — android.intent.category.ACCESSIBILITY_SHORTCUT_TARGET=Accessibility shortcut target (Android 11+), android.intent.category.ALTERNATIVE=Alternative, android.intent.category.APP_BROWSER=App browser (Android 4.0.3+), android.intent.category.APP_CALCULATOR=App calculator (Android 4.0.3+), android.intent.category.APP_CALENDAR=App calendar (Android 4.0.3+), android.intent.category.APP_CONTACTS=App contacts (Android 4.0.3+), …
  extras:  # Extras — text, number or '=expr'
  flags:  # Flags — 0x1=Grant URI read permission, 0x2=Grant URI write permission, 0x10=Exclude stopped packages, 0x40=Grant persistent URI permission (Android 4.4+), 0x80=Grant prefix URI permission (Android 5+), 0x200=Require default (Android 11+), …
```

### AdbProtocolSet

**ADB protocol set** — Set protocol used by ADB to listen for client connections.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/adb_protocol_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `host` | Hostname or IP address | text, number or '=expr' |
| `port` | Port | text, number or '=expr' |
| `security` | Connection security | true/false (stored as 1/0) or '=expr' |
| `alias` | Keychain alias | text, number or '=expr' |
| `protocol` | Protocol | one of: `1` USB, `2` TCP/IP |
| `tcpipPort` | TCP/IP port | text, number or '=expr' |

#### Template

```yaml
- id: adb_protocol_set
  block: AdbProtocolSet
  onComplete: <next block id>  # OK — next block after this action
  host:  # Hostname or IP address — text, number or '=expr'
  port:  # Port — text, number or '=expr'
  security:  # Connection security — true/false (stored as 1/0) or '=expr'
  alias:  # Keychain alias — text, number or '=expr'
  protocol:  # Protocol — 1=USB, 2=TCP/IP
  tcpipPort:  # TCP/IP port — text, number or '=expr'
```

### AdbShellCommand

**ADB shell command** — Execute a shell command through ADB.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/adb_shell_command.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `host` | Hostname or IP address | text, number or '=expr' |
| `port` | Port | text, number or '=expr' |
| `security` | Connection security | true/false (stored as 1/0) or '=expr' |
| `alias` | Keychain alias | text, number or '=expr' |
| `command` | Command line | text, number or '=expr' |
| `varStdout` | Standard output text | variable name (bare word) — output (output) |
| `varStderr` | Standard error text | variable name (bare word) — output (output) |
| `varExitCode` | Exit code | variable name (bare word) — output (output) |

#### Template

```yaml
- id: adb_shell_command
  block: AdbShellCommand
  onComplete: <next block id>  # OK — next block after this action
  host:  # Hostname or IP address — text, number or '=expr'
  port:  # Port — text, number or '=expr'
  security:  # Connection security — true/false (stored as 1/0) or '=expr'
  alias:  # Keychain alias — text, number or '=expr'
  command:  # Command line — text, number or '=expr'
  varStdout:  # Standard output text — variable name (bare word) — output
  varStderr:  # Standard error text — variable name (bare word) — output
  varExitCode:  # Exit code — variable name (bare word) — output
```

### AlternativeLaunch

**Alternative launch** — Await alternative Automate launch.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/alternative_launch.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `title` | Title | text, number or '=expr' |

#### Template

```yaml
- id: alternative_launch
  block: AlternativeLaunch
  onComplete: <next block id>  # OK — next block after this action
  title:  # Title — text, number or '=expr'
```

### AppClearCache

**App clear cache** — Clear an app’s cache.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/app_clear_cache.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |

#### Template

```yaml
- id: app_clear_cache
  block: AppClearCache
  onComplete: <next block id>  # OK — next block after this action
  packageName:  # Package — app package name text, e.g. com.android.chrome
```

### AppForeground

**App in foreground?** — App displayed in the foreground.  
Group: Apps · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/app_foreground.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `className` | Activity class | text, number or '=expr' |
| `varForegroundPackageName` | Foreground package | variable name (bare word) — output (output) |
| `varForegroundClassName` | Foreground activity class | variable name (bare word) — output (output) |

#### Template

```yaml
- id: app_foreground
  block: AppForeground
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  packageName:  # Package — app package name text, e.g. com.android.chrome
  className:  # Activity class — text, number or '=expr'
  varForegroundPackageName:  # Foreground package — variable name (bare word) — output
  varForegroundClassName:  # Foreground activity class — variable name (bare word) — output
```

### AppInstalled

**App installed?** — Check if app is installed, and get information about it.  
Group: Apps · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/app_installed.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `varPackageName` | Package | variable name (bare word) — output (output) |
| `varDisplayName` | Display name | variable name (bare word) — output (output) |
| `varVersionCode` | Version code | variable name (bare word) — output (output) |
| `varVersionName` | Version name | variable name (bare word) — output (output) |
| `varCacheSize` | Cache size (B) | variable name (bare word) — output (output) |
| `varDataSize` | Data size (B) | variable name (bare word) — output (output) |
| `varCodeSize` | Code size (B) | variable name (bare word) — output (output) |
| `varSourceDirs` | Array of APK paths | variable name (bare word) — output (output) |

#### Template

```yaml
- id: app_installed
  block: AppInstalled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  packageName:  # Package — app package name text, e.g. com.android.chrome
  varPackageName:  # Package — variable name (bare word) — output
  varDisplayName:  # Display name — variable name (bare word) — output
  varVersionCode:  # Version code — variable name (bare word) — output
  varVersionName:  # Version name — variable name (bare word) — output
  varCacheSize:  # Cache size (B) — variable name (bare word) — output
  varDataSize:  # Data size (B) — variable name (bare word) — output
  varCodeSize:  # Code size (B) — variable name (bare word) — output
  varSourceDirs:  # Array of APK paths — variable name (bare word) — output
```

### AppKill

**App kill** — Terminate an app.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/app_kill.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |

#### Template

```yaml
- id: app_kill
  block: AppKill
  onComplete: <next block id>  # OK — next block after this action
  packageName:  # Package — app package name text, e.g. com.android.chrome
```

### AppKillBackground

**App kill background** — Terminate an apps background processes.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/app_kill_background.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |

#### Template

```yaml
- id: app_kill_background
  block: AppKillBackground
  onComplete: <next block id>  # OK — next block after this action
  packageName:  # Package — app package name text, e.g. com.android.chrome
```

### AppList

**App list** — List installed app packages.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/app_list.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `flagsInclude` | Include flags | one of: `0x1` System, `0x2` Debuggable, `0x4` Has code, `0x8` Persistent, `0x10` Factory test, `0x20` Allow task reparenting, `0x40` Allow clear user data, `0x80` Updated system app, `0x100` Test only, `0x200` Supports small screens, `0x400` Supports normal screens, `0x800` Supports large screens, `0x1000` Resizeable for screens, `0x2000` Supports screen densities, `0x4000` VM safe mode, `0x8000` Allow backup, `0x10000` Kill after restore, `0x20000` Restore any version, `0x40000` External storage, `0x80000` Supports extra large screens, `0x100000` Large heap, `0x200000` Stopped, `0x400000` Support RTL (Android 4.2+), `0x800000` Installed (Android 4.2+), `0x1000000` Is data only, `0x2000000` Is game (Android 5+), `0x4000000` Full backup only (Android 5+), `0x8000000` Uses cleartext traffic (Android 6+), `0x10000000` Extract native libs (Android 6+), `0x20000000` Hardware accelerated (Android 6+), `0x40000000` Suspended (Android 7+), `0x80000000` Multiarch (Android 5+) |
| `flagsExclude` | Exclude flags | one of: `0x1` System, `0x2` Debuggable, `0x4` Has code, `0x8` Persistent, `0x10` Factory test, `0x20` Allow task reparenting, `0x40` Allow clear user data, `0x80` Updated system app, `0x100` Test only, `0x200` Supports small screens, `0x400` Supports normal screens, `0x800` Supports large screens, `0x1000` Resizeable for screens, `0x2000` Supports screen densities, `0x4000` VM safe mode, `0x8000` Allow backup, `0x10000` Kill after restore, `0x20000` Restore any version, `0x40000` External storage, `0x80000` Supports extra large screens, `0x100000` Large heap, `0x200000` Stopped, `0x400000` Support RTL (Android 4.2+), `0x800000` Installed (Android 4.2+), `0x1000000` Is data only, `0x2000000` Is game (Android 5+), `0x4000000` Full backup only (Android 5+), `0x8000000` Uses cleartext traffic (Android 6+), `0x10000000` Extract native libs (Android 6+), `0x20000000` Hardware accelerated (Android 6+), `0x40000000` Suspended (Android 7+), `0x80000000` Multiarch (Android 5+) |
| `states` | States | one of: `0x1` Enabled, `0x2` Disabled |
| `categories` | Category (Android 8+) | one of: `0x1` Unspecified, `0x2` Game, `0x4` Audio, `0x8` Video, `0x10` Image, `0x20` Social, `0x40` News, `0x80` Maps, `0x100` Productivity |
| `varPackageNames` | Array of packages | variable name (bare word) — output (output) |
| `varDisplayNames` | Array of display names | variable name (bare word) — output (output) |

#### Template

```yaml
- id: app_list
  block: AppList
  onComplete: <next block id>  # OK — next block after this action
  flagsInclude:  # Include flags — 0x1=System, 0x2=Debuggable, 0x4=Has code, 0x8=Persistent, 0x10=Factory test, 0x20=Allow task reparenting, …
  flagsExclude:  # Exclude flags — 0x1=System, 0x2=Debuggable, 0x4=Has code, 0x8=Persistent, 0x10=Factory test, 0x20=Allow task reparenting, …
  states:  # States — 0x1=Enabled, 0x2=Disabled
  categories:  # Category (Android 8+) — 0x1=Unspecified, 0x2=Game, 0x4=Audio, 0x8=Video, 0x10=Image, 0x20=Social, …
  varPackageNames:  # Array of packages — variable name (bare word) — output
  varDisplayNames:  # Array of display names — variable name (bare word) — output
```

### AppNotificationsEnabled

**App notification enabled?** — Check if an app is allowed to show notifications, or not.  
Group: Apps · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/app_notifications_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |

#### Template

```yaml
- id: app_notifications_enabled
  block: AppNotificationsEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  packageName:  # Package — app package name text, e.g. com.android.chrome
```

### AppNotificationsPriorityGet

**App notification priority get** — Get maximum notification priority for an app.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/app_notifications_priority_get.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `varPriority` | Priority | variable name (bare word) — output (output) |

#### Template

```yaml
- id: app_notifications_priority_get
  block: AppNotificationsPriorityGet
  onComplete: <next block id>  # OK — next block after this action
  packageName:  # Package — app package name text, e.g. com.android.chrome
  varPriority:  # Priority — variable name (bare word) — output
```

### AppNotificationsPrioritySet

**App notification priority set** — Set maximum notification priority for an app.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/app_notifications_priority_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `priority` | Priority | one of: `-2` Minimum, `-1` Low, `0` Default, `1` High, `2` Maximum; app default `2` |

#### Template

```yaml
- id: app_notifications_priority_set
  block: AppNotificationsPrioritySet
  onComplete: <next block id>  # OK — next block after this action
  packageName:  # Package — app package name text, e.g. com.android.chrome
  priority: 2  # Priority — -2=Minimum, -1=Low, 0=Default, 1=High, 2=Maximum
```

### AppNotificationsSetState

**App notification set state** — Enable or disable notification for an app.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/app_notifications_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `state` | Notifications | one of: `1` On, `0` Off; app default `1` |

#### Template

```yaml
- id: app_notifications_set_state
  block: AppNotificationsSetState
  onComplete: <next block id>  # OK — next block after this action
  packageName:  # Package — app package name text, e.g. com.android.chrome
  state: 1  # Notifications — 1=On, 0=Off
```

### AppNotificationsVisibilityGet

**App notification visibility get** — Get notification visibility override for an app.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/app_notifications_visibility_get.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `varVisibility` | Visibility | variable name (bare word) — output (output) |

#### Template

```yaml
- id: app_notifications_visibility_get
  block: AppNotificationsVisibilityGet
  onComplete: <next block id>  # OK — next block after this action
  packageName:  # Package — app package name text, e.g. com.android.chrome
  varVisibility:  # Visibility — variable name (bare word) — output
```

### AppNotificationsVisibilitySet

**App notification visibility set** — Override notification visibility for an app.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/app_notifications_visibility_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `visibility` | Visibility | one of: `-1000` No override, `-1` Secret, `0` Private, `1` Public; app default `-1000` |

#### Template

```yaml
- id: app_notifications_visibility_set
  block: AppNotificationsVisibilitySet
  onComplete: <next block id>  # OK — next block after this action
  packageName:  # Package — app package name text, e.g. com.android.chrome
  visibility: -1000  # Visibility — -1000=No override, -1=Secret, 0=Private, 1=Public
```

### AppOpMode

**AppOp mode?** — Check the mode of an “application operation” (run-time permission) for an app.  
Group: Apps · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/app_op_mode.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `opstr` | Operation | one of: `android:coarse_location` Coarse location, `android:fine_location` Fine location, `android:gps` GPS, `android:vibrate` Vibrate, `android:read_contacts` Read contacts, `android:write_contacts` Write contacts, `android:read_call_log` Read call log, `android:write_call_log` Write call log, `android:read_calendar` Read calendar, `android:write_calendar` Write calendar, `android:wifi_scan` Wi-Fi scan, `android:post_notification` Post notification, `android:neighboring_cells` Neighboring cells, `android:call_phone` Call phone, `android:read_sms` Read SMS, `android:write_sms` Write SMS, `android:receive_sms` Receive SMS, `android:receive_emergecy_sms` Receive emergency SMS, `android:receive_mms` Receive MMS, `android:receive_wap_push` Receive WAP push, `android:send_sms` Send SMS, `android:read_icc_sms` Read ICC SMS, `android:write_icc_sms` Write ICC SMS, `android:write_settings` Write settings, `android:system_alert_window` System alert window, `android:access_notifications` Access notifications, `android:camera` Camera, `android:record_audio` Record audio, `android:play_audio` Play audio, `android:read_clipboard` Read clipboard, `android:write_clipboard` Write clipboard, `android:take_media_buttons` Take media buttons (Android 4.4+), `android:take_audio_focus` Take audio focus (Android 4.4+), `android:audio_master_volume` Audio master volume (Android 4.4+), `android:audio_voice_volume` Audio voice volume (Android 4.4+), `android:audio_ring_volume` Audio ring volume (Android 4.4+), `android:audio_media_volume` Audio media volume (Android 4.4+), `android:audio_alarm_volume` Audio alarm volume (Android 4.4+), `android:audio_notification_volume` Audio notification volume (Android 4.4+), `android:audio_bluetooth_volume` Audio Bluetooth volume (Android 4.4+), `android:wake_lock` Wake lock (Android 4.4+), `android:monitor_location` Monitor location (Android 4.4+), `android:monitor_high_power_location` Monitor high power location (Android 4.4+), `android:get_usage_stats` Get usage stats (Android 4.4+), `android:mute_microphone` Mute microphone (Android 4.4+), `android:toast_window` Toast window (Android 4.4+), `android:project_media` Project media (Android 4.4+), `android:activate_vpn` Activate VPN (Android 4.4+), `android:write_wallpaper` Write wallpaper (Android 6+), `android:assist_structure` Assist structure (Android 6+), `android:assist_screenshot` Assist screenshot (Android 6+), `android:read_phone_state` Read phone state (Android 6+), `android:add_voicemail` Add voicemail (Android 6+), `android:use_sip` Use SIP (Android 6+), `android:process_outgoing_calls` Process outgoing calls (Android 6+), `android:use_fingerprint` Use fingerprint (Android 6+), `android:body_sensors` Body sensors (Android 6+), `android:read_cell_broadcasts` Read cell broadcasts (Android 6+), `android:mock_location` Mock location (Android 6+), `android:read_external_storage` Read external storage (Android 6+), `android:write_external_storage` Write external storage (Android 6+), `android:turn_screen_on` Turn screen on (Android 6+), `android:get_accounts` Get accounts (Android 6+), `android:run_in_background` Run in background (Android 7+), `android:audio_accessibility_volume` Audio accessibility volume (Android 8+), `android:read_phone_numbers` Read phone numbers (Android 8+), `android:request_install_packages` Request install packages (Android 8+), `android:picture_in_picture` Picture in picture (Android 8+), `android:instant_app_start_foreground` Instant app start foreground (Android 8+), `android:answer_phone_calls` Answer phone calls (Android 8+), `android:run_any_in_background` Run any in background (Android 9+), `android:change_wifi_state` Change Wi-Fi state (Android 9+), `android:request_delete_packages` Request delete packages (Android 9+), `android:bind_accessibility_service` Bind accessibility service (Android 9+), `android:accept_handover` Accept handover (Android 9+), `android:manage_ipsec_tunnels` Manage IPsec tunnels (Android 9+), `android:start_foreground` Start foreground (Android 9+), `android:bluetooth_scan` Bluetooth scan (Android 9+), `android:use_biometric` Use biometric (Android 10+), `android:activity_recognition` Activity recognition (Android 10+), `android:sms_financial_transactions` SMS financial transactions (Android 10+), `android:read_media_audio` Read media audio (Android 10+), `android:write_media_audio` Write media audio (Android 10+), `android:read_media_video` Read media video (Android 10+), `android:write_media_video` Write media video (Android 10+), `android:read_media_images` Read media images (Android 10+), `android:write_media_images` Write media images (Android 10+), `android:legacy_storage` Legacy storage (Android 10+), `android:access_accessibility` Access accessibility (Android 10+), `android:read_device_identifiers` Read device identifiers (Android 10+), `android:access_media_location` Access media location (Android 11+), `android:query_all_packages` Query all packages (Android 11+), `android:manage_external_storage` Manage external storage (Android 11+), `android:interact_across_profiles` Interact across profiles (Android 11+), `android:activate_platform_vpn` Activate platform VPN (Android 11+), `android:loader_usage_stats` Loader usage stats (Android 11+), `android:auto_revoke_permissions_if_unused` Auto-revoke permissions if unused (Android 11+), `android:auto_revoke_managed_by_installer` Auto-revoke managed by installer (Android 11+), `android:no_isolated_storage` No isolated storage (Android 11+), `android:phone_call_microphone` Phone call microphone (Android 12+), `android:phone_call_camera` Phone call using camera (Android 12+), `android:record_audio_hotword` Record audio hotword (Android 12+), `android:manage_ongoing_calls` Manage ongoing calls (Android 12+), `android:manage_credentials` Manage credentials (Android 12+), `android:use_icc_auth_with_device_identifier` Use ICC auth with device identifier (Android 12+), `android:record_audio_output` Record audio output (Android 12+), `android:schedule_exact_alarm` Schedule exact alarm (Android 12+), `android:fine_location_source` Fine location source (Android 12+), `android:coarse_location_source` Coarse location source (Android 12+), `android:manage_media` Manage media (Android 12+), `android:bluetooth_connect` Bluetooth connect (Android 12+), `android:uwb_ranging` UWB ranging (Android 12+), `android:activity_recognition_source` Activity recognition source (Android 12+), `android:bluetooth_advertise` Bluetooth advertise (Android 12+), `android:record_incoming_phone_audio` Record incoming phone audio (Android 12+), `android:nearby_wifi_devices` Nearby Wi-Fi devices (Android 13+), `android:establish_vpn_service` Establish VPN service (Android 13+), `android:establish_vpn_manager` Establish VPN manager (Android 13+), `android:access_restricted_settings` Access restricted settings (Android 13+), `android:receive_ambient_trigger_audio` Receive ambient trigger audio (Android 13+), `android:receive_explicit_user_interaction_audio` Receive explicit user interaction audio (Android 14+), `android:run_user_initiated_jobs` Run user initiated jobs (Android 14+), `android:read_media_visual_user_selected` Read media visual user selected (Android 14+), `android:system_exempt_from_suspension` System exempt from suspension (Android 14+), `android:system_exempt_from_dismissible_notifications` System exempt from dismissible notifications (Android 14+), `android:read_write_health_data` Read/Write health data (Android 14+), `android:foreground_service_special_use` Foreground service special use (Android 14+), `android:system_exempt_from_power_restrictions` System exempt from power restrictions (Android 14+), `android:system_exempt_from_hibernation` System exempt from hibernation (Android 14+), `android:system_exempt_from_activity_bg_start_restriction` System exempt from activity background start restriction (Android 14+), `android:capture_consentless_bugreport_on_userdebug_build` Capture consentless bugreport on userdebug build (Android 14+), `android:use_full_screen_intent` Use full screen intent (Android 14+), `android:camera_sandboxed` Camera sandboxed (Android 14+), `android:record_audio_sandboxed` Record audio sandboxed (Android 14+) |
| `mode` | Mode | one of: `0x1` Allow, `0x2` Ignore, `0x4` Error, `0x8` Default (Android 5+), `0x10` Foreground (Android 10+) |
| `varCurrentMode` | Current mode | variable name (bare word) |

#### Template

```yaml
- id: app_op_mode
  block: AppOpMode
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  packageName:  # Package — app package name text, e.g. com.android.chrome
  opstr:  # Operation — android:coarse_location=Coarse location, android:fine_location=Fine location, android:gps=GPS, android:vibrate=Vibrate, android:read_contacts=Read contacts, android:write_contacts=Write contacts, …
  mode:  # Mode — 0x1=Allow, 0x2=Ignore, 0x4=Error, 0x8=Default (Android 5+), 0x10=Foreground (Android 10+)
  varCurrentMode:  # Current mode — variable name (bare word)
```

### AppOpModeSet

**AppOp mode set** — Set the mode for an “application operation” (run-time permission) for an app.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/app_op_mode_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `opstr` | Operation | one of: `android:coarse_location` Coarse location, `android:fine_location` Fine location, `android:gps` GPS, `android:vibrate` Vibrate, `android:read_contacts` Read contacts, `android:write_contacts` Write contacts, `android:read_call_log` Read call log, `android:write_call_log` Write call log, `android:read_calendar` Read calendar, `android:write_calendar` Write calendar, `android:wifi_scan` Wi-Fi scan, `android:post_notification` Post notification, `android:neighboring_cells` Neighboring cells, `android:call_phone` Call phone, `android:read_sms` Read SMS, `android:write_sms` Write SMS, `android:receive_sms` Receive SMS, `android:receive_emergecy_sms` Receive emergency SMS, `android:receive_mms` Receive MMS, `android:receive_wap_push` Receive WAP push, `android:send_sms` Send SMS, `android:read_icc_sms` Read ICC SMS, `android:write_icc_sms` Write ICC SMS, `android:write_settings` Write settings, `android:system_alert_window` System alert window, `android:access_notifications` Access notifications, `android:camera` Camera, `android:record_audio` Record audio, `android:play_audio` Play audio, `android:read_clipboard` Read clipboard, `android:write_clipboard` Write clipboard, `android:take_media_buttons` Take media buttons (Android 4.4+), `android:take_audio_focus` Take audio focus (Android 4.4+), `android:audio_master_volume` Audio master volume (Android 4.4+), `android:audio_voice_volume` Audio voice volume (Android 4.4+), `android:audio_ring_volume` Audio ring volume (Android 4.4+), `android:audio_media_volume` Audio media volume (Android 4.4+), `android:audio_alarm_volume` Audio alarm volume (Android 4.4+), `android:audio_notification_volume` Audio notification volume (Android 4.4+), `android:audio_bluetooth_volume` Audio Bluetooth volume (Android 4.4+), `android:wake_lock` Wake lock (Android 4.4+), `android:monitor_location` Monitor location (Android 4.4+), `android:monitor_high_power_location` Monitor high power location (Android 4.4+), `android:get_usage_stats` Get usage stats (Android 4.4+), `android:mute_microphone` Mute microphone (Android 4.4+), `android:toast_window` Toast window (Android 4.4+), `android:project_media` Project media (Android 4.4+), `android:activate_vpn` Activate VPN (Android 4.4+), `android:write_wallpaper` Write wallpaper (Android 6+), `android:assist_structure` Assist structure (Android 6+), `android:assist_screenshot` Assist screenshot (Android 6+), `android:read_phone_state` Read phone state (Android 6+), `android:add_voicemail` Add voicemail (Android 6+), `android:use_sip` Use SIP (Android 6+), `android:process_outgoing_calls` Process outgoing calls (Android 6+), `android:use_fingerprint` Use fingerprint (Android 6+), `android:body_sensors` Body sensors (Android 6+), `android:read_cell_broadcasts` Read cell broadcasts (Android 6+), `android:mock_location` Mock location (Android 6+), `android:read_external_storage` Read external storage (Android 6+), `android:write_external_storage` Write external storage (Android 6+), `android:turn_screen_on` Turn screen on (Android 6+), `android:get_accounts` Get accounts (Android 6+), `android:run_in_background` Run in background (Android 7+), `android:audio_accessibility_volume` Audio accessibility volume (Android 8+), `android:read_phone_numbers` Read phone numbers (Android 8+), `android:request_install_packages` Request install packages (Android 8+), `android:picture_in_picture` Picture in picture (Android 8+), `android:instant_app_start_foreground` Instant app start foreground (Android 8+), `android:answer_phone_calls` Answer phone calls (Android 8+), `android:run_any_in_background` Run any in background (Android 9+), `android:change_wifi_state` Change Wi-Fi state (Android 9+), `android:request_delete_packages` Request delete packages (Android 9+), `android:bind_accessibility_service` Bind accessibility service (Android 9+), `android:accept_handover` Accept handover (Android 9+), `android:manage_ipsec_tunnels` Manage IPsec tunnels (Android 9+), `android:start_foreground` Start foreground (Android 9+), `android:bluetooth_scan` Bluetooth scan (Android 9+), `android:use_biometric` Use biometric (Android 10+), `android:activity_recognition` Activity recognition (Android 10+), `android:sms_financial_transactions` SMS financial transactions (Android 10+), `android:read_media_audio` Read media audio (Android 10+), `android:write_media_audio` Write media audio (Android 10+), `android:read_media_video` Read media video (Android 10+), `android:write_media_video` Write media video (Android 10+), `android:read_media_images` Read media images (Android 10+), `android:write_media_images` Write media images (Android 10+), `android:legacy_storage` Legacy storage (Android 10+), `android:access_accessibility` Access accessibility (Android 10+), `android:read_device_identifiers` Read device identifiers (Android 10+), `android:access_media_location` Access media location (Android 11+), `android:query_all_packages` Query all packages (Android 11+), `android:manage_external_storage` Manage external storage (Android 11+), `android:interact_across_profiles` Interact across profiles (Android 11+), `android:activate_platform_vpn` Activate platform VPN (Android 11+), `android:loader_usage_stats` Loader usage stats (Android 11+), `android:auto_revoke_permissions_if_unused` Auto-revoke permissions if unused (Android 11+), `android:auto_revoke_managed_by_installer` Auto-revoke managed by installer (Android 11+), `android:no_isolated_storage` No isolated storage (Android 11+), `android:phone_call_microphone` Phone call microphone (Android 12+), `android:phone_call_camera` Phone call using camera (Android 12+), `android:record_audio_hotword` Record audio hotword (Android 12+), `android:manage_ongoing_calls` Manage ongoing calls (Android 12+), `android:manage_credentials` Manage credentials (Android 12+), `android:use_icc_auth_with_device_identifier` Use ICC auth with device identifier (Android 12+), `android:record_audio_output` Record audio output (Android 12+), `android:schedule_exact_alarm` Schedule exact alarm (Android 12+), `android:fine_location_source` Fine location source (Android 12+), `android:coarse_location_source` Coarse location source (Android 12+), `android:manage_media` Manage media (Android 12+), `android:bluetooth_connect` Bluetooth connect (Android 12+), `android:uwb_ranging` UWB ranging (Android 12+), `android:activity_recognition_source` Activity recognition source (Android 12+), `android:bluetooth_advertise` Bluetooth advertise (Android 12+), `android:record_incoming_phone_audio` Record incoming phone audio (Android 12+), `android:nearby_wifi_devices` Nearby Wi-Fi devices (Android 13+), `android:establish_vpn_service` Establish VPN service (Android 13+), `android:establish_vpn_manager` Establish VPN manager (Android 13+), `android:access_restricted_settings` Access restricted settings (Android 13+), `android:receive_ambient_trigger_audio` Receive ambient trigger audio (Android 13+), `android:receive_explicit_user_interaction_audio` Receive explicit user interaction audio (Android 14+), `android:run_user_initiated_jobs` Run user initiated jobs (Android 14+), `android:read_media_visual_user_selected` Read media visual user selected (Android 14+), `android:system_exempt_from_suspension` System exempt from suspension (Android 14+), `android:system_exempt_from_dismissible_notifications` System exempt from dismissible notifications (Android 14+), `android:read_write_health_data` Read/Write health data (Android 14+), `android:foreground_service_special_use` Foreground service special use (Android 14+), `android:system_exempt_from_power_restrictions` System exempt from power restrictions (Android 14+), `android:system_exempt_from_hibernation` System exempt from hibernation (Android 14+), `android:system_exempt_from_activity_bg_start_restriction` System exempt from activity background start restriction (Android 14+), `android:capture_consentless_bugreport_on_userdebug_build` Capture consentless bugreport on userdebug build (Android 14+), `android:use_full_screen_intent` Use full screen intent (Android 14+), `android:camera_sandboxed` Camera sandboxed (Android 14+), `android:record_audio_sandboxed` Record audio sandboxed (Android 14+) |
| `mode` | Mode | one of: `0x1` Allow, `0x2` Ignore, `0x4` Error, `0x8` Default (Android 5+), `0x10` Foreground (Android 10+) |

#### Template

```yaml
- id: app_op_mode_set
  block: AppOpModeSet
  onComplete: <next block id>  # OK — next block after this action
  packageName:  # Package — app package name text, e.g. com.android.chrome
  opstr:  # Operation — android:coarse_location=Coarse location, android:fine_location=Fine location, android:gps=GPS, android:vibrate=Vibrate, android:read_contacts=Read contacts, android:write_contacts=Write contacts, …
  mode:  # Mode — 0x1=Allow, 0x2=Ignore, 0x4=Error, 0x8=Default (Android 5+), 0x10=Foreground (Android 10+)
```

### AppPick

**App pick?** — Let user pick an app package.  
Group: Apps · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/app_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `flagsInclude` | Include flags | one of: `0x1` System, `0x2` Debuggable, `0x4` Has code, `0x8` Persistent, `0x10` Factory test, `0x20` Allow task reparenting, `0x40` Allow clear user data, `0x80` Updated system app, `0x100` Test only, `0x200` Supports small screens, `0x400` Supports normal screens, `0x800` Supports large screens, `0x1000` Resizeable for screens, `0x2000` Supports screen densities, `0x4000` VM safe mode, `0x8000` Allow backup, `0x10000` Kill after restore, `0x20000` Restore any version, `0x40000` External storage, `0x80000` Supports extra large screens, `0x100000` Large heap, `0x200000` Stopped, `0x400000` Support RTL (Android 4.2+), `0x800000` Installed (Android 4.2+), `0x1000000` Is data only, `0x2000000` Is game (Android 5+), `0x4000000` Full backup only (Android 5+), `0x8000000` Uses cleartext traffic (Android 6+), `0x10000000` Extract native libs (Android 6+), `0x20000000` Hardware accelerated (Android 6+), `0x40000000` Suspended (Android 7+), `0x80000000` Multiarch (Android 5+) |
| `flagsExclude` | Exclude flags | one of: `0x1` System, `0x2` Debuggable, `0x4` Has code, `0x8` Persistent, `0x10` Factory test, `0x20` Allow task reparenting, `0x40` Allow clear user data, `0x80` Updated system app, `0x100` Test only, `0x200` Supports small screens, `0x400` Supports normal screens, `0x800` Supports large screens, `0x1000` Resizeable for screens, `0x2000` Supports screen densities, `0x4000` VM safe mode, `0x8000` Allow backup, `0x10000` Kill after restore, `0x20000` Restore any version, `0x40000` External storage, `0x80000` Supports extra large screens, `0x100000` Large heap, `0x200000` Stopped, `0x400000` Support RTL (Android 4.2+), `0x800000` Installed (Android 4.2+), `0x1000000` Is data only, `0x2000000` Is game (Android 5+), `0x4000000` Full backup only (Android 5+), `0x8000000` Uses cleartext traffic (Android 6+), `0x10000000` Extract native libs (Android 6+), `0x20000000` Hardware accelerated (Android 6+), `0x40000000` Suspended (Android 7+), `0x80000000` Multiarch (Android 5+) |
| `states` | States | one of: `0x1` Enabled, `0x2` Disabled |
| `varPackageName` | Picked package | variable name (bare word) — output (output) |

#### Template

```yaml
- id: app_pick
  block: AppPick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  flagsInclude:  # Include flags — 0x1=System, 0x2=Debuggable, 0x4=Has code, 0x8=Persistent, 0x10=Factory test, 0x20=Allow task reparenting, …
  flagsExclude:  # Exclude flags — 0x1=System, 0x2=Debuggable, 0x4=Has code, 0x8=Persistent, 0x10=Factory test, 0x20=Allow task reparenting, …
  states:  # States — 0x1=Enabled, 0x2=Disabled
  varPackageName:  # Picked package — variable name (bare word) — output
```

### AppUsage

**App usage** — Get app usage statistics.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/app_usage.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `minTimestamp` | Minimum timestamp | time in seconds since epoch ('=Now', '=date(...)')  |
| `maxTimestamp` | Maximum timestamp | time in seconds since epoch ('=Now', '=date(...)')  |
| `interval` | Interval | one of: `4` Best fit for given range, `0` Daily, `1` Weekly, `2` Monthly, `3` Yearly |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `statistic` | Statistic | one of: `1` Foreground, `2` Foreground service (Android 10+), `3` Visible (Android 10+) |
| `varUsageDuration` | Usage duration (seconds) | variable name (bare word) — output (output) |
| `varLastUsedTimestamp` | Last used (timestamp) | variable name (bare word) — output (output) |
| `varStatsStartTimestamp` | Stats start (timestamp) | variable name (bare word) — output (output) |
| `varStatsEndTimestamp` | Stats end (timestamp) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: app_usage
  block: AppUsage
  onComplete: <next block id>  # OK — next block after this action
  minTimestamp:  # Minimum timestamp — time in seconds since epoch ('=Now', '=date(...)') 
  maxTimestamp:  # Maximum timestamp — time in seconds since epoch ('=Now', '=date(...)') 
  interval:  # Interval — 4=Best fit for given range, 0=Daily, 1=Weekly, 2=Monthly, 3=Yearly
  packageName:  # Package — app package name text, e.g. com.android.chrome
  statistic:  # Statistic — 1=Foreground, 2=Foreground service (Android 10+), 3=Visible (Android 10+)
  varUsageDuration:  # Usage duration (seconds) — variable name (bare word) — output
  varLastUsedTimestamp:  # Last used (timestamp) — variable name (bare word) — output
  varStatsStartTimestamp:  # Stats start (timestamp) — variable name (bare word) — output
  varStatsEndTimestamp:  # Stats end (timestamp) — variable name (bare word) — output
```

### BroadcastReceive

**Broadcast receive** — Await a system or app broadcast.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/broadcast_receive.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `action` | Action | one of: `android.intent.action.AIRPLANE_MODE` Airplane mode, `android.intent.action.BATTERY_CHANGED` Battery changed, `android.intent.action.BATTERY_LOW` Battery low, `android.intent.action.BATTERY_OKAY` Battery okay, `android.intent.action.BOOT_COMPLETED` Boot completed, `android.intent.action.CAMERA_BUTTON` Camera button, `android.intent.action.CLOSE_SYSTEM_DIALOGS` Close system dialogs, `android.intent.action.CONFIGURATION_CHANGED` Configuration changed, `android.intent.action.DATE_CHANGED` Date changed, `android.intent.action.DEVICE_STORAGE_LOW` Device storage low, `android.intent.action.DEVICE_STORAGE_OK` Device storage OK, `android.intent.action.DOCK_EVENT` Dock event, `android.intent.action.DREAMING_STARTED` Dreaming started, `android.intent.action.DREAMING_STOPPED` Dreaming stopped, `android.intent.action.EXTERNAL_APPLICATIONS_AVAILABLE` External applications available, `android.intent.action.EXTERNAL_APPLICATIONS_UNAVAILABLE` External applications unavailable, `android.intent.action.GTALK_CONNECTED` GTalk connected, `android.intent.action.GTALK_DISCONNECTED` GTalk disconnected, `android.intent.action.HEADSET_PLUG` Headset plug, `android.intent.action.INPUT_METHOD_CHANGED` Input method changed, `android.intent.action.LOCALE_CHANGED` Locale changed, `android.intent.action.MANAGE_PACKAGE_STORAGE` Manage package storage, `android.intent.action.MEDIA_BAD_REMOVAL` Media bad removal, `android.intent.action.MEDIA_BUTTON` Media button, `android.intent.action.MEDIA_CHECKING` Media checking, `android.intent.action.MEDIA_EJECT` Media eject, `android.intent.action.MEDIA_MOUNTED` Media mounted, `android.intent.action.MEDIA_NOFS` No file-system, `android.intent.action.MEDIA_REMOVED` Media removed, `android.intent.action.MEDIA_SCANNER_FINISHED` Media scanner finished, `android.intent.action.MEDIA_SCANNER_SCAN_FILE` Media scanner scan file, `android.intent.action.MEDIA_SCANNER_STARTED` Media scanner started, `android.intent.action.MEDIA_SHARED` Media shared, `android.intent.action.MEDIA_UNMOUNTABLE` Media unmountable, `android.intent.action.MEDIA_UNMOUNTED` Media unmounted, `android.intent.action.MY_PACKAGE_REPLACED` My package replaced, `android.intent.action.NEW_OUTGOING_CALL` New outgoing call, `android.intent.action.PACKAGE_ADDED` Package added, `android.intent.action.PACKAGE_CHANGED` Package changed, `android.intent.action.PACKAGE_DATA_CLEARED` Package data cleared, `android.intent.action.PACKAGE_FIRST_LAUNCH` Package first launch, `android.intent.action.PACKAGE_FULLY_REMOVED` Package fully removed, `android.intent.action.PACKAGE_NEEDS_VERIFICATION` Package needs verification, `android.intent.action.PACKAGE_REMOVED` Package removed, `android.intent.action.PACKAGE_REPLACED` Package replaced, `android.intent.action.PACKAGE_RESTARTED` Package restarted, `android.intent.action.PACKAGE_VERIFIED` Package verified, `android.intent.action.ACTION_POWER_CONNECTED` Power connected, `android.intent.action.ACTION_POWER_DISCONNECTED` Power disconnected, `android.intent.action.PROVIDER_CHANGED` Provider changed, `android.intent.action.QUICK_CLOCK` Quick clock, `android.intent.action.REBOOT` Reboot, `android.intent.action.SCREEN_OFF` Screen off, `android.intent.action.SCREEN_ON` Screen on, `android.intent.action.ACTION_SHUTDOWN` Shutdown, `android.intent.action.TIMEZONE_CHANGED` Timezone changed, `android.intent.action.TIME_SET` Time set, `android.intent.action.TIME_TICK` Time tick, `android.intent.action.UID_REMOVED` UID removed, `android.intent.action.USER_BACKGROUND` User background, `android.intent.action.USER_FOREGROUND` User foreground, `android.intent.action.USER_PRESENT` User present, `android.intent.action.WALLPAPER_CHANGED` Wallpaper changed, `android.app.action.NEXT_ALARM_CLOCK_CHANGED` Next AlarmClock changed (Android 5+), `android.media.AUDIO_BECOMING_NOISY` Audio becoming noisy, `android.media.HDMI_AUDIO_PLUG` HDMI audio plug (Android 5+), `android.os.action.CHARGING` Charging (Android 6+), `android.os.action.DISCHARGING` Discharging (Android 6+), `android.bluetooth.device.action.BOND_STATE_CHANGED` Bond state changed, `android.bluetooth.device.action.PAIRING_REQUEST` Pairing request (Android 4.4+), `android.hardware.action.NEW_PICTURE` New picture, `android.hardware.action.NEW_VIDEO` New video, `android.net.conn.BACKGROUND_DATA_SETTING_CHANGED` Background data setting changed, `android.net.conn.CAPTIVE_PORTAL` Captive portal (Android 6+), `android.net.conn.RESTRICT_BACKGROUND_CHANGED` Restrict background changed (Android 7+), `android.net.conn.CONNECTIVITY_CHANGE` Connectivity change, `android.hardware.usb.action.USB_ACCESSORY_ATTACHED` USB accessory attached, `android.hardware.usb.action.USB_ACCESSORY_DETACHED` USB accessory detached, `android.hardware.usb.action.USB_DEVICE_ATTACHED` USB device attached, `android.hardware.usb.action.USB_DEVICE_DETACHED` USB device detached, `android.net.wifi.action.WIFI_NETWORK_SUGGESTION_POST_CONNECTION` Wi-Fi network suggestion post connection (Android 10+), `android.net.wifi.action.WIFI_SCAN_AVAILABILITY_CHANGED` Wi-Fi scan availability changed (Android 11+), `com.llamalab.automate.intent.action.SERVICE_STARTED` Automate service started |
| `categories` | Category | text, number or '=expr' |
| `uriScheme` | URI scheme | one of: `content` Content, `file` File, `ftp` FTP, `http` HTTP, `mailto` Mail-To, `package` Package, `sms` SMS, `tel` Tel |
| `uriAuthority` | URI authority | text, number or '=expr' |
| `uriPath` | URI path | text, number or '=expr' |
| `mimeType` | MIME type | text, number or '=expr' |
| `useSticky` | Use sticky | true/false (stored as 1/0) or '=expr' |
| `varBroadcastAction` | Broadcast action | variable name (bare word) — output (output) |
| `varBroadcastCategories` | Array of broadcast categories | variable name (bare word) — output (output) |
| `varBroadcastUri` | Broadcast URI | variable name (bare word) — output (output) |
| `varBroadcastMimeType` | Broadcast MIME type | variable name (bare word) — output (output) |
| `varBroadcastExtras` | Dictionary with broadcast extras | variable name (bare word) — output (output) |

#### Template

```yaml
- id: broadcast_receive
  block: BroadcastReceive
  onComplete: <next block id>  # OK — next block after this action
  action:  # Action — android.intent.action.AIRPLANE_MODE=Airplane mode, android.intent.action.BATTERY_CHANGED=Battery changed, android.intent.action.BATTERY_LOW=Battery low, android.intent.action.BATTERY_OKAY=Battery okay, android.intent.action.BOOT_COMPLETED=Boot completed, android.intent.action.CAMERA_BUTTON=Camera button, …
  categories:  # Category — text, number or '=expr'
  uriScheme:  # URI scheme — content=Content, file=File, ftp=FTP, http=HTTP, mailto=Mail-To, package=Package, …
  uriAuthority:  # URI authority — text, number or '=expr'
  uriPath:  # URI path — text, number or '=expr'
  mimeType:  # MIME type — text, number or '=expr'
  useSticky:  # Use sticky — true/false (stored as 1/0) or '=expr'
  varBroadcastAction:  # Broadcast action — variable name (bare word) — output
  varBroadcastCategories:  # Array of broadcast categories — variable name (bare word) — output
  varBroadcastUri:  # Broadcast URI — variable name (bare word) — output
  varBroadcastMimeType:  # Broadcast MIME type — variable name (bare word) — output
  varBroadcastExtras:  # Dictionary with broadcast extras — variable name (bare word) — output
```

### BroadcastSend

**Broadcast send** — Send an app broadcast.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/broadcast_send.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `className` | Receiver class | text, number or '=expr' |
| `action` | Action | one of: `android.intent.action.AIRPLANE_MODE` Airplane mode, `android.intent.action.BATTERY_CHANGED` Battery changed, `android.intent.action.BATTERY_LOW` Battery low, `android.intent.action.BATTERY_OKAY` Battery okay, `android.intent.action.BOOT_COMPLETED` Boot completed, `android.intent.action.CAMERA_BUTTON` Camera button, `android.intent.action.CLOSE_SYSTEM_DIALOGS` Close system dialogs, `android.intent.action.CONFIGURATION_CHANGED` Configuration changed, `android.intent.action.DATE_CHANGED` Date changed, `android.intent.action.DEVICE_STORAGE_LOW` Device storage low, `android.intent.action.DEVICE_STORAGE_OK` Device storage OK, `android.intent.action.DOCK_EVENT` Dock event, `android.intent.action.DREAMING_STARTED` Dreaming started, `android.intent.action.DREAMING_STOPPED` Dreaming stopped, `android.intent.action.EXTERNAL_APPLICATIONS_AVAILABLE` External applications available, `android.intent.action.EXTERNAL_APPLICATIONS_UNAVAILABLE` External applications unavailable, `android.intent.action.GTALK_CONNECTED` GTalk connected, `android.intent.action.GTALK_DISCONNECTED` GTalk disconnected, `android.intent.action.HEADSET_PLUG` Headset plug, `android.intent.action.INPUT_METHOD_CHANGED` Input method changed, `android.intent.action.LOCALE_CHANGED` Locale changed, `android.intent.action.MANAGE_PACKAGE_STORAGE` Manage package storage, `android.intent.action.MEDIA_BAD_REMOVAL` Media bad removal, `android.intent.action.MEDIA_BUTTON` Media button, `android.intent.action.MEDIA_CHECKING` Media checking, `android.intent.action.MEDIA_EJECT` Media eject, `android.intent.action.MEDIA_MOUNTED` Media mounted, `android.intent.action.MEDIA_NOFS` No file-system, `android.intent.action.MEDIA_REMOVED` Media removed, `android.intent.action.MEDIA_SCANNER_FINISHED` Media scanner finished, `android.intent.action.MEDIA_SCANNER_SCAN_FILE` Media scanner scan file, `android.intent.action.MEDIA_SCANNER_STARTED` Media scanner started, `android.intent.action.MEDIA_SHARED` Media shared, `android.intent.action.MEDIA_UNMOUNTABLE` Media unmountable, `android.intent.action.MEDIA_UNMOUNTED` Media unmounted, `android.intent.action.MY_PACKAGE_REPLACED` My package replaced, `android.intent.action.NEW_OUTGOING_CALL` New outgoing call, `android.intent.action.PACKAGE_ADDED` Package added, `android.intent.action.PACKAGE_CHANGED` Package changed, `android.intent.action.PACKAGE_DATA_CLEARED` Package data cleared, `android.intent.action.PACKAGE_FIRST_LAUNCH` Package first launch, `android.intent.action.PACKAGE_FULLY_REMOVED` Package fully removed, `android.intent.action.PACKAGE_NEEDS_VERIFICATION` Package needs verification, `android.intent.action.PACKAGE_REMOVED` Package removed, `android.intent.action.PACKAGE_REPLACED` Package replaced, `android.intent.action.PACKAGE_RESTARTED` Package restarted, `android.intent.action.PACKAGE_VERIFIED` Package verified, `android.intent.action.ACTION_POWER_CONNECTED` Power connected, `android.intent.action.ACTION_POWER_DISCONNECTED` Power disconnected, `android.intent.action.PROVIDER_CHANGED` Provider changed, `android.intent.action.QUICK_CLOCK` Quick clock, `android.intent.action.REBOOT` Reboot, `android.intent.action.SCREEN_OFF` Screen off, `android.intent.action.SCREEN_ON` Screen on, `android.intent.action.ACTION_SHUTDOWN` Shutdown, `android.intent.action.TIMEZONE_CHANGED` Timezone changed, `android.intent.action.TIME_SET` Time set, `android.intent.action.TIME_TICK` Time tick, `android.intent.action.UID_REMOVED` UID removed, `android.intent.action.USER_BACKGROUND` User background, `android.intent.action.USER_FOREGROUND` User foreground, `android.intent.action.USER_PRESENT` User present, `android.intent.action.WALLPAPER_CHANGED` Wallpaper changed, `android.app.action.NEXT_ALARM_CLOCK_CHANGED` Next AlarmClock changed (Android 5+), `android.media.AUDIO_BECOMING_NOISY` Audio becoming noisy, `android.media.HDMI_AUDIO_PLUG` HDMI audio plug (Android 5+), `android.os.action.CHARGING` Charging (Android 6+), `android.os.action.DISCHARGING` Discharging (Android 6+), `android.bluetooth.device.action.BOND_STATE_CHANGED` Bond state changed, `android.bluetooth.device.action.PAIRING_REQUEST` Pairing request (Android 4.4+), `android.hardware.action.NEW_PICTURE` New picture, `android.hardware.action.NEW_VIDEO` New video, `android.net.conn.BACKGROUND_DATA_SETTING_CHANGED` Background data setting changed, `android.net.conn.CAPTIVE_PORTAL` Captive portal (Android 6+), `android.net.conn.RESTRICT_BACKGROUND_CHANGED` Restrict background changed (Android 7+), `android.net.conn.CONNECTIVITY_CHANGE` Connectivity change, `android.hardware.usb.action.USB_ACCESSORY_ATTACHED` USB accessory attached, `android.hardware.usb.action.USB_ACCESSORY_DETACHED` USB accessory detached, `android.hardware.usb.action.USB_DEVICE_ATTACHED` USB device attached, `android.hardware.usb.action.USB_DEVICE_DETACHED` USB device detached, `android.net.wifi.action.WIFI_NETWORK_SUGGESTION_POST_CONNECTION` Wi-Fi network suggestion post connection (Android 10+), `android.net.wifi.action.WIFI_SCAN_AVAILABILITY_CHANGED` Wi-Fi scan availability changed (Android 11+), `com.llamalab.automate.intent.action.SERVICE_STARTED` Automate service started |
| `uri` | Data URI | text, number or '=expr' |
| `mimeType` | MIME type | text, number or '=expr' |
| `categories` | Category | text, number or '=expr' |
| `extras` | Extras | text, number or '=expr' |
| `flags` | Flags | one of: `0x1` Grant URI read permission, `0x2` Grant URI write permission, `0x4` From background, `0x10` Exclude stopped packages, `0x40` Grant persistent URI permission (Android 4.4+), `0x80` Grant prefix URI permission (Android 5+), `0x10000000` Foreground (Android 4.1+), `0x40000000` Registered only |

#### Template

```yaml
- id: broadcast_send
  block: BroadcastSend
  onComplete: <next block id>  # OK — next block after this action
  packageName:  # Package — app package name text, e.g. com.android.chrome
  className:  # Receiver class — text, number or '=expr'
  action:  # Action — android.intent.action.AIRPLANE_MODE=Airplane mode, android.intent.action.BATTERY_CHANGED=Battery changed, android.intent.action.BATTERY_LOW=Battery low, android.intent.action.BATTERY_OKAY=Battery okay, android.intent.action.BOOT_COMPLETED=Boot completed, android.intent.action.CAMERA_BUTTON=Camera button, …
  uri:  # Data URI — text, number or '=expr'
  mimeType:  # MIME type — text, number or '=expr'
  categories:  # Category — text, number or '=expr'
  extras:  # Extras — text, number or '=expr'
  flags:  # Flags — 0x1=Grant URI read permission, 0x2=Grant URI write permission, 0x4=From background, 0x10=Exclude stopped packages, 0x40=Grant persistent URI permission (Android 4.4+), 0x80=Grant prefix URI permission (Android 5+), …
```

### BroadcastSendOrdered

**Broadcast decision?** — Send an “ordered” app broadcast and await result.  
Group: Apps · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/broadcast_send_ordered.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `className` | Receiver class | text, number or '=expr' |
| `action` | Action | one of: `android.intent.action.AIRPLANE_MODE` Airplane mode, `android.intent.action.BATTERY_CHANGED` Battery changed, `android.intent.action.BATTERY_LOW` Battery low, `android.intent.action.BATTERY_OKAY` Battery okay, `android.intent.action.BOOT_COMPLETED` Boot completed, `android.intent.action.CAMERA_BUTTON` Camera button, `android.intent.action.CLOSE_SYSTEM_DIALOGS` Close system dialogs, `android.intent.action.CONFIGURATION_CHANGED` Configuration changed, `android.intent.action.DATE_CHANGED` Date changed, `android.intent.action.DEVICE_STORAGE_LOW` Device storage low, `android.intent.action.DEVICE_STORAGE_OK` Device storage OK, `android.intent.action.DOCK_EVENT` Dock event, `android.intent.action.DREAMING_STARTED` Dreaming started, `android.intent.action.DREAMING_STOPPED` Dreaming stopped, `android.intent.action.EXTERNAL_APPLICATIONS_AVAILABLE` External applications available, `android.intent.action.EXTERNAL_APPLICATIONS_UNAVAILABLE` External applications unavailable, `android.intent.action.GTALK_CONNECTED` GTalk connected, `android.intent.action.GTALK_DISCONNECTED` GTalk disconnected, `android.intent.action.HEADSET_PLUG` Headset plug, `android.intent.action.INPUT_METHOD_CHANGED` Input method changed, `android.intent.action.LOCALE_CHANGED` Locale changed, `android.intent.action.MANAGE_PACKAGE_STORAGE` Manage package storage, `android.intent.action.MEDIA_BAD_REMOVAL` Media bad removal, `android.intent.action.MEDIA_BUTTON` Media button, `android.intent.action.MEDIA_CHECKING` Media checking, `android.intent.action.MEDIA_EJECT` Media eject, `android.intent.action.MEDIA_MOUNTED` Media mounted, `android.intent.action.MEDIA_NOFS` No file-system, `android.intent.action.MEDIA_REMOVED` Media removed, `android.intent.action.MEDIA_SCANNER_FINISHED` Media scanner finished, `android.intent.action.MEDIA_SCANNER_SCAN_FILE` Media scanner scan file, `android.intent.action.MEDIA_SCANNER_STARTED` Media scanner started, `android.intent.action.MEDIA_SHARED` Media shared, `android.intent.action.MEDIA_UNMOUNTABLE` Media unmountable, `android.intent.action.MEDIA_UNMOUNTED` Media unmounted, `android.intent.action.MY_PACKAGE_REPLACED` My package replaced, `android.intent.action.NEW_OUTGOING_CALL` New outgoing call, `android.intent.action.PACKAGE_ADDED` Package added, `android.intent.action.PACKAGE_CHANGED` Package changed, `android.intent.action.PACKAGE_DATA_CLEARED` Package data cleared, `android.intent.action.PACKAGE_FIRST_LAUNCH` Package first launch, `android.intent.action.PACKAGE_FULLY_REMOVED` Package fully removed, `android.intent.action.PACKAGE_NEEDS_VERIFICATION` Package needs verification, `android.intent.action.PACKAGE_REMOVED` Package removed, `android.intent.action.PACKAGE_REPLACED` Package replaced, `android.intent.action.PACKAGE_RESTARTED` Package restarted, `android.intent.action.PACKAGE_VERIFIED` Package verified, `android.intent.action.ACTION_POWER_CONNECTED` Power connected, `android.intent.action.ACTION_POWER_DISCONNECTED` Power disconnected, `android.intent.action.PROVIDER_CHANGED` Provider changed, `android.intent.action.QUICK_CLOCK` Quick clock, `android.intent.action.REBOOT` Reboot, `android.intent.action.SCREEN_OFF` Screen off, `android.intent.action.SCREEN_ON` Screen on, `android.intent.action.ACTION_SHUTDOWN` Shutdown, `android.intent.action.TIMEZONE_CHANGED` Timezone changed, `android.intent.action.TIME_SET` Time set, `android.intent.action.TIME_TICK` Time tick, `android.intent.action.UID_REMOVED` UID removed, `android.intent.action.USER_BACKGROUND` User background, `android.intent.action.USER_FOREGROUND` User foreground, `android.intent.action.USER_PRESENT` User present, `android.intent.action.WALLPAPER_CHANGED` Wallpaper changed, `android.app.action.NEXT_ALARM_CLOCK_CHANGED` Next AlarmClock changed (Android 5+), `android.media.AUDIO_BECOMING_NOISY` Audio becoming noisy, `android.media.HDMI_AUDIO_PLUG` HDMI audio plug (Android 5+), `android.os.action.CHARGING` Charging (Android 6+), `android.os.action.DISCHARGING` Discharging (Android 6+), `android.bluetooth.device.action.BOND_STATE_CHANGED` Bond state changed, `android.bluetooth.device.action.PAIRING_REQUEST` Pairing request (Android 4.4+), `android.hardware.action.NEW_PICTURE` New picture, `android.hardware.action.NEW_VIDEO` New video, `android.net.conn.BACKGROUND_DATA_SETTING_CHANGED` Background data setting changed, `android.net.conn.CAPTIVE_PORTAL` Captive portal (Android 6+), `android.net.conn.RESTRICT_BACKGROUND_CHANGED` Restrict background changed (Android 7+), `android.net.conn.CONNECTIVITY_CHANGE` Connectivity change, `android.hardware.usb.action.USB_ACCESSORY_ATTACHED` USB accessory attached, `android.hardware.usb.action.USB_ACCESSORY_DETACHED` USB accessory detached, `android.hardware.usb.action.USB_DEVICE_ATTACHED` USB device attached, `android.hardware.usb.action.USB_DEVICE_DETACHED` USB device detached, `android.net.wifi.action.WIFI_NETWORK_SUGGESTION_POST_CONNECTION` Wi-Fi network suggestion post connection (Android 10+), `android.net.wifi.action.WIFI_SCAN_AVAILABILITY_CHANGED` Wi-Fi scan availability changed (Android 11+), `com.llamalab.automate.intent.action.SERVICE_STARTED` Automate service started |
| `uri` | Data URI | text, number or '=expr' |
| `mimeType` | MIME type | text, number or '=expr' |
| `categories` | Category | text, number or '=expr' |
| `extras` | Extras | text, number or '=expr' |
| `flags` | Flags | one of: `0x1` Grant URI read permission, `0x2` Grant URI write permission, `0x4` From background, `0x10` Exclude stopped packages, `0x40` Grant persistent URI permission (Android 4.4+), `0x80` Grant prefix URI permission (Android 5+), `0x8000000` No abort (Android 4.4+), `0x10000000` Foreground (Android 4.1+), `0x40000000` Registered only |
| `varResultCode` | Result code | variable name (bare word) — output (output) |
| `varResultData` | Result data | variable name (bare word) — output (output) |
| `varResultExtras` | Result extras dictionary | variable name (bare word) — output (output) |

#### Template

```yaml
- id: broadcast_send_ordered
  block: BroadcastSendOrdered
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  packageName:  # Package — app package name text, e.g. com.android.chrome
  className:  # Receiver class — text, number or '=expr'
  action:  # Action — android.intent.action.AIRPLANE_MODE=Airplane mode, android.intent.action.BATTERY_CHANGED=Battery changed, android.intent.action.BATTERY_LOW=Battery low, android.intent.action.BATTERY_OKAY=Battery okay, android.intent.action.BOOT_COMPLETED=Boot completed, android.intent.action.CAMERA_BUTTON=Camera button, …
  uri:  # Data URI — text, number or '=expr'
  mimeType:  # MIME type — text, number or '=expr'
  categories:  # Category — text, number or '=expr'
  extras:  # Extras — text, number or '=expr'
  flags:  # Flags — 0x1=Grant URI read permission, 0x2=Grant URI write permission, 0x4=From background, 0x10=Exclude stopped packages, 0x40=Grant persistent URI permission (Android 4.4+), 0x80=Grant prefix URI permission (Android 5+), …
  varResultCode:  # Result code — variable name (bare word) — output
  varResultData:  # Result data — variable name (bare word) — output
  varResultExtras:  # Result extras dictionary — variable name (bare word) — output
```

### GoogleAssistantAction

**Google Assistant action** — Await a voice action from Google Assistant.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/google_assistant_action.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `varSpokenText` | Spoken text | variable name (bare word) — output (output) |

#### Template

```yaml
- id: google_assistant_action
  block: GoogleAssistantAction
  onComplete: <next block id>  # OK — next block after this action
  varSpokenText:  # Spoken text — variable name (bare word) — output
```

### LogAwait

**Log await** — Await a message logged by an app or system component.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/log_await.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `log` | Log | one of: `main` Main, `radio` Radio, `events` Events, `system` System, `crash` Crash (Android 5+), `kernel` Kernel (Android 6+), `security` Security (Android 8+), `stats` Stats (Android 9+) |
| `tag` | Tag | text, number or '=expr' |
| `message` | Message | text, number or '=expr' |
| `priority` | Priority | one of: `0` Unknown, `1` Default level, `2` Verbose, `3` Debug, `4` Info, `5` Warn, `6` Error, `7` Fatal |
| `packageName` | Package (Android 10+) | app package name text, e.g. com.android.chrome |
| `varLoggedMessage` | Logged message (array) | variable name (bare word) — output (output) |
| `varLoggedTime` | Logged time (timestamp) | variable name (bare word) — output (output) |
| `varLoggingUidName` | Logging UID name (Android 10+) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: log_await
  block: LogAwait
  onComplete: <next block id>  # OK — next block after this action
  log:  # Log — main=Main, radio=Radio, events=Events, system=System, crash=Crash (Android 5+), kernel=Kernel (Android 6+), …
  tag:  # Tag — text, number or '=expr'
  message:  # Message — text, number or '=expr'
  priority:  # Priority — 0=Unknown, 1=Default level, 2=Verbose, 3=Debug, 4=Info, 5=Warn, …
  packageName:  # Package (Android 10+) — app package name text, e.g. com.android.chrome
  varLoggedMessage:  # Logged message (array) — variable name (bare word) — output
  varLoggedTime:  # Logged time (timestamp) — variable name (bare word) — output
  varLoggingUidName:  # Logging UID name (Android 10+) — variable name (bare word) — output
```

### PlugInCondition

**Plug-in decision?** — State of a Tasker/Locale plug-in “condition”.  
Group: Apps · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/plugin_condition.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `plugin` |  | embed |

#### Template

```yaml
- id: plug_in_condition
  block: PlugInCondition
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  plugin:  #  — embed
```

### PlugInEvent

**Plug-in event** — Await a Tasker plug-in “event”.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/plugin_event.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `plugin` |  | embed |

#### Template

```yaml
- id: plug_in_event
  block: PlugInEvent
  onComplete: <next block id>  # OK — next block after this action
  plugin:  #  — embed
```

### PlugInSetting

**Plug-in action** — Perform a Tasker/Locale plug-in “setting” action.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/plugin_setting.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` |  | integer option |
| `plugin` |  | embed |

#### Template

```yaml
- id: plug_in_setting
  block: PlugInSetting
  onComplete: <next block id>  # OK — next block after this action
  continuity:  #  — integer option
  plugin:  #  — embed
```

### PreferredActivity

**Preferred activity?** — Get default app activity for a particular task.  
Group: Apps · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/preferred_activity.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `className` | Activity class | text, number or '=expr' |
| `action` | Action | one of: `android.intent.action.ALL_APPS` All apps, `android.intent.action.ANSWER` Answer, `android.intent.action.APP_ERROR` App error, `android.intent.action.ASSIST` Assist, `android.intent.action.ATTACH_DATA` Attach data, `android.intent.action.AUTO_REVOKE_PERMISSIONS` Auto revoke permissions (Android 11+), `android.intent.action.BUG_REPORT` Bug report, `android.intent.action.CHOOSER` Chooser, `android.intent.action.CREATE_DOCUMENT` Create document (Android 4.4+), `android.intent.action.CREATE_REMINDER` Create reminder (Android 11+), `android.intent.action.CREATE_SHORTCUT` Create shortcut, `android.intent.action.DEFINE` Define (Android 10+), `android.intent.action.DELETE` Delete, `android.intent.action.DIAL` Dial, `android.intent.action.EDIT` Edit, `android.intent.action.GET_CONTENT` Get content, `android.intent.action.INSERT` Insert, `android.intent.action.INSERT_OR_EDIT` Insert or edit, `android.intent.action.INSTALL_PACKAGE` Install package, `com.llamalab.automate.intent.action.INSTALL_PACKAGE` Install package workaround, `android.intent.action.MAIN` Main, `android.intent.action.MANAGE_NETWORK_USAGE` Manage network usage, `android.intent.action.OPEN_DOCUMENT` Open document (Android 4.4.+), `android.intent.action.OPEN_DOCUMENT_TREE` Open document tree (Android 5+), `android.intent.action.PASTE` Paste, `android.intent.action.PICK` Pick, `android.intent.action.PICK_ACTIVITY` Pick activity, `android.intent.action.POWER_USAGE_SUMMARY` Power usage summary, `android.intent.action.QUICK_VIEW` Quick view (Android 7+), `android.intent.action.RUN` Run, `android.intent.action.SAFETY_CENTER` Safety center (Android 13+), `android.intent.action.SEARCH` Search, `android.intent.action.SEARCH_LONG_PRESS` Search long press, `android.intent.action.SEND` Send, `android.intent.action.SENDTO` Send to, `android.intent.action.SEND_MULTIPLE` Send multiple, `android.intent.action.SET_WALLPAPER` Set wallpaper, `android.intent.action.SHOW_APP_INFO` Show app info (Android 7+), `android.intent.action.SHOW_WORK_APPS` Show work apps (Android 13+), `android.intent.action.SYNC` Sync, `android.intent.action.SYSTEM_TUTORIAL` System tutorial, `android.intent.action.TRANSLATE` Translate (Android 10+), `android.intent.action.UNINSTALL_PACKAGE` Uninstall package, `android.intent.action.VIEW` View, `android.intent.action.VIEW_LOCUS` View locus (Android 11+), `android.intent.action.VOICE_COMMAND` Voice command, `android.intent.action.WEB_SEARCH` Web search, `android.settings.ACCESSIBILITY_SETTINGS` Accessibility settings, `android.settings.ADD_ACCOUNT_SETTINGS` Add account settings, `android.settings.ADVANCED_MEMORY_PROTECTION_SETTINGS` Advanced_memory protection settings (Android 14+), `android.settings.AIRPLANE_MODE_SETTINGS` Airplane mode settings, `android.settings.ALL_APPS_NOTIFICATION_SETTINGS` All apps notification settings (Android 13+), `android.settings.APN_SETTINGS` APN settings, `android.settings.APPLICATION_DETAILS_SETTINGS` Application details settings, `android.settings.APPLICATION_DEVELOPMENT_SETTINGS` Application development settings, `android.settings.APPLICATION_SETTINGS` Application settings, `android.settings.APP_LOCALE_SETTINGS` App locale settings (Android 13+), `android.settings.APP_NOTIFICATION_BUBBLE_SETTINGS` App notification bubble settings (Android 10+), `android.settings.APP_NOTIFICATION_SETTINGS` App notification settings (Android 8+), `android.settings.APP_OPEN_BY_DEFAULT_SETTINGS` App open by default settings (Android 12+), `android.settings.APP_SEARCH_SETTINGS` App search settings (Android 10+), `android.settings.action.APP_USAGE_SETTINGS` App usage settings (Android 10+), `android.settings.AUTO_ROTATE_SETTINGS` Auto rotate settings (Android 12+), `android.settings.BATTERY_SAVER_SETTINGS` Battery saver settings (Android 5.1+), `android.settings.BIOMETRIC_ENROLL` Biometric enroll (Android 11+), `android.settings.BLUETOOTH_SETTINGS` Bluetooth settings, `android.settings.CAPTIONING_SETTINGS` Captioning settings (Android 4.4+), `android.settings.CAST_SETTINGS` Cast settings (Android 5+), `android.settings.CHANNEL_NOTIFICATION_SETTINGS` Channel notification settings (Android 8+), `android.settings.ACTION_CONDITION_PROVIDER_SETTINGS` Condition provider settings (Android 11+), `android.settings.DATA_ROAMING_SETTINGS` Data roaming settings, `android.settings.DATE_SETTINGS` Date settings, `android.settings.DEVICE_INFO_SETTINGS` Device info settings, `android.settings.DISPLAY_SETTINGS` Display settings, `android.settings.DREAM_SETTINGS` Dream settings (Android 4.3+), `android.settings.HARD_KEYBOARD_SETTINGS` Hard keyboard setting (Android 7+), `android.settings.HOME_SETTINGS` Home settings (Android 4.4+), `android.settings.IGNORE_BACKGROUND_DATA_RESTRICTIONS_SETTINGS` Ignore background data restrictions settings (Android 7+), `android.settings.IGNORE_BATTERY_OPTIMIZATION_SETTINGS` Ignore battery optimization settings (Android 6+), `android.settings.INPUT_METHOD_SETTINGS` Input method settings, `android.settings.INPUT_METHOD_SUBTYPE_SETTINGS` Input method subtype settings, `android.settings.INTERNAL_STORAGE_SETTINGS` Internal storage settings, `android.settings.LOCALE_SETTINGS` Locale settings, `android.settings.LOCATION_SOURCE_SETTINGS` Location source settings, `android.settings.MANAGE_ALL_APPLICATIONS_SETTINGS` Manage all applications settings, `android.settings.MANAGE_ALL_FILES_ACCESS_PERMISSION` Manage all files access permission (Android 11+), `android.settings.MANAGE_ALL_SIM_PROFILES_SETTINGS` Manage all SIM profiles settings (Android 12+), `android.settings.MANAGE_APPLICATIONS_SETTINGS` Manage applications settings, `android.settings.MANAGE_APP_ALL_FILES_ACCESS_PERMISSION` Manage app all files access permission (Android 11+), `android.settings.MANAGE_APP_USE_FULL_SCREEN_INTENT` Manage app use full screen intent (Android 14+), `android.settings.MANAGE_DEFAULT_APPS_SETTINGS` Manage default apps settings (Android 7+), `android.settings.action.MANAGE_OVERLAY_PERMISSION` Manage overlay permission (Android 6+), `android.settings.MANAGE_SUPERVISOR_RESTRICTED_SETTING` Manage supervisor restricted setting (Android 13+), `android.settings.MANAGE_UNKNOWN_APP_SOURCES` Manage unknown app sources (Android 8+), `android.settings.action.MANAGE_WRITE_SETTINGS` Manage write settings (Android 6+), `android.settings.MEMORY_CARD_SETTINGS` Memory card settings, `android.settings.NETWORK_OPERATOR_SETTINGS` Network operator settings, `android.settings.NFCSHARING_SETTINGS` NFC Sharing settings, `android.settings.NFC_PAYMENT_SETTINGS` NFC payment settings (Android 4.4+), `android.settings.NFC_SETTINGS` NFC settings (Android 4.1+), `android.settings.NIGHT_DISPLAY_SETTINGS` Night display settings (Android 8+), `android.settings.NOTIFICATION_ASSISTANT_SETTINGS` Notification assistant settings (Android 10+), `android.settings.NOTIFICATION_LISTENER_DETAIL_SETTINGS` Notification listener detail settings (Android 11+), `android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS` Notification listener settings (Android 5.1+), `android.settings.NOTIFICATION_POLICY_ACCESS_SETTINGS` Notification policy access settings (Android 6+), `android.settings.ACTION_PRINT_SETTINGS` Print settings (Android 4.4+), `android.settings.PRIVACY_SETTINGS` Privacy settings, `android.settings.PROCESS_WIFI_EASY_CONNECT_URI` Process Wi-Fi Easy Connect URI (Android 10+), `android.settings.QUICK_ACCESS_WALLET_SETTINGS` Quick Access Wallet settings (Android 11+), `android.settings.QUICK_LAUNCH_SETTINGS` Quick launch settings, `android.settings.REGIONAL_PREFERENCES_SETTINGS` Regional preferences settings (Android 14+), `android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` Request ignore battery optimizations (Android 6+), `android.settings.REQUEST_MANAGE_MEDIA` Request manage media (Android 12+), `android.settings.REQUEST_SCHEDULE_EXACT_ALARM` Request schedule exact alarm (Android 12+), `android.settings.REQUEST_SET_AUTOFILL_SERVICE` Request set Autofill service (Android 8+), `android.search.action.SEARCH_SETTINGS` Search settings, `android.settings.SECURITY_SETTINGS` Security settings, `android.settings.SETTINGS` Settings, `android.settings.SHOW_REGULATORY_INFO` Show regulatory info (Android 4.4+), `android.settings.SHOW_WORK_POLICY_INFO` Show Work Policy info (Android 11+), `android.settings.SOUND_SETTINGS` Sound settings, `android.settings.SYNC_SETTINGS` Sync settings, `android.settings.USAGE_ACCESS_SETTINGS` Usage access settings (Android 4.4+), `android.settings.USER_DICTIONARY_SETTINGS` User dictionary settings, `android.settings.VOICE_INPUT_SETTINGS` Voice input settings (Android 4.4+), `android.settings.VPN_SETTINGS` VPN settings (Android 7+), `android.settings.VR_LISTENER_SETTINGS` VR listener settings (Android 7+), `android.settings.WEBVIEW_SETTINGS` WebView settings (Android 7+), `android.settings.WIFI_ADD_NETWORKS` Wi-Fi add networks (Android 11+), `android.settings.WIFI_IP_SETTINGS` Wi-Fi IP settings, `android.settings.WIFI_SETTINGS` Wi-Fi settings, `android.settings.WIRELESS_SETTINGS` Wireless settings, `android.settings.ZEN_MODE_PRIORITY_SETTINGS` Zen mode priority settings (Android 8+), `android.intent.action.DISMISS_ALARM` Dismiss alarm (Android 6+), `android.intent.action.DISMISS_TIMER` Dismiss timer (Android 9+), `android.intent.action.SET_ALARM` Set alarm, `android.intent.action.SET_TIMER` Set timer (Android 4.4+), `android.intent.action.SHOW_ALARMS` Show alarms (Android 4.4+), `android.intent.action.SHOW_TIMERS` Show timers (Android 8+), `android.intent.action.SNOOZE_ALARM` Snooze alarm (Android 6+), `android.bluetooth.adapter.action.REQUEST_ENABLE` Bluetooth request enable, `android.bluetooth.adapter.action.REQUEST_DISCOVERABLE` Bluetooth request discoverable, `android.intent.action.MEDIA_SEARCH` Media search, `android.media.action.IMAGE_CAPTURE` Image capture, `android.media.action.IMAGE_CAPTURE_SECURE` Image capture secure (Android 4.2+), `android.media.action.MEDIA_PLAY_FROM_SEARCH` Media play from search, `android.media.action.STILL_IMAGE_CAMERA` Still image camera, `android.media.action.STILL_IMAGE_CAMERA_SECURE` Still image camera secure (Android 4.2+), `android.media.action.TEXT_OPEN_FROM_SEARCH` Text open from search (Android 4.2+), `android.media.action.VIDEO_CAMERA` Video camera, `android.media.action.VIDEO_CAPTURE` Video capture, `android.media.action.VIDEO_PLAY_FROM_SEARCH` Video play from search (Android 4.2+), `android.provider.action.REVIEW` Review (Android 10+), `android.provider.action.REVIEW_SECURE` Review secure (Android 10+), `android.provider.MediaStore.RECORD_SOUND` Record sound, `android.os.storage.action.CLEAR_APP_CACHE` Clear app cache (Android 11+), `android.os.storage.action.MANAGE_STORAGE` Manage storage (Android 7.1+), `android.service.wallpaper.CHANGE_LIVE_WALLPAPER` Change live wallpaper (Android 4.1+), `android.service.wallpaper.CROP_AND_SET_WALLPAPER` Crop and set wallpaper (Android 4.4+), `android.service.wallpaper.LIVE_WALLPAPER_CHOOSER` Live wallpaper chooser, `android.net.wifi.PICK_WIFI_NETWORK` Pick Wi-Fi network, `android.net.wifi.action.REQUEST_SCAN_ALWAYS_AVAILABLE` Request scan always available (Android 4.3+) |
| `uri` | Data URI | text, number or '=expr' |
| `mimeType` | MIME type | text, number or '=expr' |
| `categories` | Category | one of: `android.intent.category.ACCESSIBILITY_SHORTCUT_TARGET` Accessibility shortcut target (Android 11+), `android.intent.category.ALTERNATIVE` Alternative, `android.intent.category.APP_BROWSER` App browser (Android 4.0.3+), `android.intent.category.APP_CALCULATOR` App calculator (Android 4.0.3+), `android.intent.category.APP_CALENDAR` App calendar (Android 4.0.3+), `android.intent.category.APP_CONTACTS` App contacts (Android 4.0.3+), `android.intent.category.APP_EMAIL` App e-mail, `android.intent.category.APP_FILES` App files (Android 10+), `android.intent.category.APP_GALLERY` App gallery (Android 4.0.3+), `android.intent.category.APP_MAPS` App maps (Android 4.0.3+), `android.intent.category.APP_MARKET` App market, `android.intent.category.APP_MESSAGING` App messaging (Android 4.0.3+), `android.intent.category.APP_MUSIC` App music (Android 4.0.3+), `android.intent.category.BROWSABLE` Browsable, `android.intent.category.CAR_DOCK` Car dock, `android.intent.category.CAR_MODE` Car mode, `android.intent.category.DEFAULT` Default, `android.intent.category.DESK_DOCK` Desk dock, `android.intent.category.DEVELOPMENT_PREFERENCE` Development preference, `android.intent.category.EMBED` Embed, `android.intent.category.FRAMEWORK_INSTRUMENTATION_TEST` Framework instrumentation test, `android.intent.category.HE_DESK_DOCK` Desk mode (high-end), `android.intent.category.HOME` Home, `android.intent.category.INFO` Info, `android.intent.category.LAUNCHER` Launcher, `android.intent.category.LEANBACK_LAUNCHER` Leanback launcher (Android 5+), `android.intent.category.LE_DESK_DOCK` Desk dock (low-end), `android.intent.category.MONKEY` Monkey, `android.intent.category.OPENABLE` Openable, `android.intent.category.PREFERENCE` Preference, `android.intent.category.SAMPLE_CODE` Sample code, `android.intent.category.SECONDARY_HOME` Secondary home (Android 10+), `android.intent.category.SELECTED_ALTERNATIVE` Selected alternative, `android.intent.category.TAB` Tab, `android.intent.category.TEST` Test, `android.intent.category.TYPED_OPENABLE` Typed open (Android 8+), `android.intent.category.UNIT_TEST` Unit test, `android.intent.category.VOICE` Voice (Android 6+), `android.intent.category.VR_HOME` VR home (Android 8+) |
| `varPreferredPackageName` | Preferred package | variable name (bare word) — output (output) |
| `varPreferredClassName` | Preferred activity class | variable name (bare word) — output (output) |
| `varDisplayName` | Display name | variable name (bare word) — output (output) |

#### Template

```yaml
- id: preferred_activity
  block: PreferredActivity
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  packageName:  # Package — app package name text, e.g. com.android.chrome
  className:  # Activity class — text, number or '=expr'
  action:  # Action — android.intent.action.ALL_APPS=All apps, android.intent.action.ANSWER=Answer, android.intent.action.APP_ERROR=App error, android.intent.action.ASSIST=Assist, android.intent.action.ATTACH_DATA=Attach data, android.intent.action.AUTO_REVOKE_PERMISSIONS=Auto revoke permissions (Android 11+), …
  uri:  # Data URI — text, number or '=expr'
  mimeType:  # MIME type — text, number or '=expr'
  categories:  # Category — android.intent.category.ACCESSIBILITY_SHORTCUT_TARGET=Accessibility shortcut target (Android 11+), android.intent.category.ALTERNATIVE=Alternative, android.intent.category.APP_BROWSER=App browser (Android 4.0.3+), android.intent.category.APP_CALCULATOR=App calculator (Android 4.0.3+), android.intent.category.APP_CALENDAR=App calendar (Android 4.0.3+), android.intent.category.APP_CONTACTS=App contacts (Android 4.0.3+), …
  varPreferredPackageName:  # Preferred package — variable name (bare word) — output
  varPreferredClassName:  # Preferred activity class — variable name (bare word) — output
  varDisplayName:  # Display name — variable name (bare word) — output
```

### ProfileQuietModeEnabled

**Profile quiet mode enabled?** — Check if a work profile is in quiet mode  
Group: Apps · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/profile_quiet_mode_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |

#### Template

```yaml
- id: profile_quiet_mode_enabled
  block: ProfileQuietModeEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
```

### ProfileQuietModeRequest

**Profile quiet mode request** — Request to enable or disable quiet mode in a work profile.  
Group: Apps · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/profile_quiet_mode_request.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `state` | Quiet mode | one of: `1` On, `0` Off |
| `flags` | No credentials (Android 11+) | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: profile_quiet_mode_request
  block: ProfileQuietModeRequest
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  state:  # Quiet mode — 1=On, 0=Off
  flags:  # No credentials (Android 11+) — true/false (stored as 1/0) or '=expr'
```

### ResolveActivity

**Resolve activity?** — Resolve an app activity.  
Group: Apps · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/resolve_activity.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `2` Maybe immediately, `1` When user picked; app default `1` |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `className` | Activity class | text, number or '=expr' |
| `action` | Action | one of: `android.intent.action.ALL_APPS` All apps, `android.intent.action.ANSWER` Answer, `android.intent.action.APP_ERROR` App error, `android.intent.action.ASSIST` Assist, `android.intent.action.ATTACH_DATA` Attach data, `android.intent.action.AUTO_REVOKE_PERMISSIONS` Auto revoke permissions (Android 11+), `android.intent.action.BUG_REPORT` Bug report, `android.intent.action.CHOOSER` Chooser, `android.intent.action.CREATE_DOCUMENT` Create document (Android 4.4+), `android.intent.action.CREATE_REMINDER` Create reminder (Android 11+), `android.intent.action.CREATE_SHORTCUT` Create shortcut, `android.intent.action.DEFINE` Define (Android 10+), `android.intent.action.DELETE` Delete, `android.intent.action.DIAL` Dial, `android.intent.action.EDIT` Edit, `android.intent.action.GET_CONTENT` Get content, `android.intent.action.INSERT` Insert, `android.intent.action.INSERT_OR_EDIT` Insert or edit, `android.intent.action.INSTALL_PACKAGE` Install package, `com.llamalab.automate.intent.action.INSTALL_PACKAGE` Install package workaround, `android.intent.action.MAIN` Main, `android.intent.action.MANAGE_NETWORK_USAGE` Manage network usage, `android.intent.action.OPEN_DOCUMENT` Open document (Android 4.4.+), `android.intent.action.OPEN_DOCUMENT_TREE` Open document tree (Android 5+), `android.intent.action.PASTE` Paste, `android.intent.action.PICK` Pick, `android.intent.action.PICK_ACTIVITY` Pick activity, `android.intent.action.POWER_USAGE_SUMMARY` Power usage summary, `android.intent.action.QUICK_VIEW` Quick view (Android 7+), `android.intent.action.RUN` Run, `android.intent.action.SAFETY_CENTER` Safety center (Android 13+), `android.intent.action.SEARCH` Search, `android.intent.action.SEARCH_LONG_PRESS` Search long press, `android.intent.action.SEND` Send, `android.intent.action.SENDTO` Send to, `android.intent.action.SEND_MULTIPLE` Send multiple, `android.intent.action.SET_WALLPAPER` Set wallpaper, `android.intent.action.SHOW_APP_INFO` Show app info (Android 7+), `android.intent.action.SHOW_WORK_APPS` Show work apps (Android 13+), `android.intent.action.SYNC` Sync, `android.intent.action.SYSTEM_TUTORIAL` System tutorial, `android.intent.action.TRANSLATE` Translate (Android 10+), `android.intent.action.UNINSTALL_PACKAGE` Uninstall package, `android.intent.action.VIEW` View, `android.intent.action.VIEW_LOCUS` View locus (Android 11+), `android.intent.action.VOICE_COMMAND` Voice command, `android.intent.action.WEB_SEARCH` Web search, `android.settings.ACCESSIBILITY_SETTINGS` Accessibility settings, `android.settings.ADD_ACCOUNT_SETTINGS` Add account settings, `android.settings.ADVANCED_MEMORY_PROTECTION_SETTINGS` Advanced_memory protection settings (Android 14+), `android.settings.AIRPLANE_MODE_SETTINGS` Airplane mode settings, `android.settings.ALL_APPS_NOTIFICATION_SETTINGS` All apps notification settings (Android 13+), `android.settings.APN_SETTINGS` APN settings, `android.settings.APPLICATION_DETAILS_SETTINGS` Application details settings, `android.settings.APPLICATION_DEVELOPMENT_SETTINGS` Application development settings, `android.settings.APPLICATION_SETTINGS` Application settings, `android.settings.APP_LOCALE_SETTINGS` App locale settings (Android 13+), `android.settings.APP_NOTIFICATION_BUBBLE_SETTINGS` App notification bubble settings (Android 10+), `android.settings.APP_NOTIFICATION_SETTINGS` App notification settings (Android 8+), `android.settings.APP_OPEN_BY_DEFAULT_SETTINGS` App open by default settings (Android 12+), `android.settings.APP_SEARCH_SETTINGS` App search settings (Android 10+), `android.settings.action.APP_USAGE_SETTINGS` App usage settings (Android 10+), `android.settings.AUTO_ROTATE_SETTINGS` Auto rotate settings (Android 12+), `android.settings.BATTERY_SAVER_SETTINGS` Battery saver settings (Android 5.1+), `android.settings.BIOMETRIC_ENROLL` Biometric enroll (Android 11+), `android.settings.BLUETOOTH_SETTINGS` Bluetooth settings, `android.settings.CAPTIONING_SETTINGS` Captioning settings (Android 4.4+), `android.settings.CAST_SETTINGS` Cast settings (Android 5+), `android.settings.CHANNEL_NOTIFICATION_SETTINGS` Channel notification settings (Android 8+), `android.settings.ACTION_CONDITION_PROVIDER_SETTINGS` Condition provider settings (Android 11+), `android.settings.DATA_ROAMING_SETTINGS` Data roaming settings, `android.settings.DATE_SETTINGS` Date settings, `android.settings.DEVICE_INFO_SETTINGS` Device info settings, `android.settings.DISPLAY_SETTINGS` Display settings, `android.settings.DREAM_SETTINGS` Dream settings (Android 4.3+), `android.settings.HARD_KEYBOARD_SETTINGS` Hard keyboard setting (Android 7+), `android.settings.HOME_SETTINGS` Home settings (Android 4.4+), `android.settings.IGNORE_BACKGROUND_DATA_RESTRICTIONS_SETTINGS` Ignore background data restrictions settings (Android 7+), `android.settings.IGNORE_BATTERY_OPTIMIZATION_SETTINGS` Ignore battery optimization settings (Android 6+), `android.settings.INPUT_METHOD_SETTINGS` Input method settings, `android.settings.INPUT_METHOD_SUBTYPE_SETTINGS` Input method subtype settings, `android.settings.INTERNAL_STORAGE_SETTINGS` Internal storage settings, `android.settings.LOCALE_SETTINGS` Locale settings, `android.settings.LOCATION_SOURCE_SETTINGS` Location source settings, `android.settings.MANAGE_ALL_APPLICATIONS_SETTINGS` Manage all applications settings, `android.settings.MANAGE_ALL_FILES_ACCESS_PERMISSION` Manage all files access permission (Android 11+), `android.settings.MANAGE_ALL_SIM_PROFILES_SETTINGS` Manage all SIM profiles settings (Android 12+), `android.settings.MANAGE_APPLICATIONS_SETTINGS` Manage applications settings, `android.settings.MANAGE_APP_ALL_FILES_ACCESS_PERMISSION` Manage app all files access permission (Android 11+), `android.settings.MANAGE_APP_USE_FULL_SCREEN_INTENT` Manage app use full screen intent (Android 14+), `android.settings.MANAGE_DEFAULT_APPS_SETTINGS` Manage default apps settings (Android 7+), `android.settings.action.MANAGE_OVERLAY_PERMISSION` Manage overlay permission (Android 6+), `android.settings.MANAGE_SUPERVISOR_RESTRICTED_SETTING` Manage supervisor restricted setting (Android 13+), `android.settings.MANAGE_UNKNOWN_APP_SOURCES` Manage unknown app sources (Android 8+), `android.settings.action.MANAGE_WRITE_SETTINGS` Manage write settings (Android 6+), `android.settings.MEMORY_CARD_SETTINGS` Memory card settings, `android.settings.NETWORK_OPERATOR_SETTINGS` Network operator settings, `android.settings.NFCSHARING_SETTINGS` NFC Sharing settings, `android.settings.NFC_PAYMENT_SETTINGS` NFC payment settings (Android 4.4+), `android.settings.NFC_SETTINGS` NFC settings (Android 4.1+), `android.settings.NIGHT_DISPLAY_SETTINGS` Night display settings (Android 8+), `android.settings.NOTIFICATION_ASSISTANT_SETTINGS` Notification assistant settings (Android 10+), `android.settings.NOTIFICATION_LISTENER_DETAIL_SETTINGS` Notification listener detail settings (Android 11+), `android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS` Notification listener settings (Android 5.1+), `android.settings.NOTIFICATION_POLICY_ACCESS_SETTINGS` Notification policy access settings (Android 6+), `android.settings.ACTION_PRINT_SETTINGS` Print settings (Android 4.4+), `android.settings.PRIVACY_SETTINGS` Privacy settings, `android.settings.PROCESS_WIFI_EASY_CONNECT_URI` Process Wi-Fi Easy Connect URI (Android 10+), `android.settings.QUICK_ACCESS_WALLET_SETTINGS` Quick Access Wallet settings (Android 11+), `android.settings.QUICK_LAUNCH_SETTINGS` Quick launch settings, `android.settings.REGIONAL_PREFERENCES_SETTINGS` Regional preferences settings (Android 14+), `android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` Request ignore battery optimizations (Android 6+), `android.settings.REQUEST_MANAGE_MEDIA` Request manage media (Android 12+), `android.settings.REQUEST_SCHEDULE_EXACT_ALARM` Request schedule exact alarm (Android 12+), `android.settings.REQUEST_SET_AUTOFILL_SERVICE` Request set Autofill service (Android 8+), `android.search.action.SEARCH_SETTINGS` Search settings, `android.settings.SECURITY_SETTINGS` Security settings, `android.settings.SETTINGS` Settings, `android.settings.SHOW_REGULATORY_INFO` Show regulatory info (Android 4.4+), `android.settings.SHOW_WORK_POLICY_INFO` Show Work Policy info (Android 11+), `android.settings.SOUND_SETTINGS` Sound settings, `android.settings.SYNC_SETTINGS` Sync settings, `android.settings.USAGE_ACCESS_SETTINGS` Usage access settings (Android 4.4+), `android.settings.USER_DICTIONARY_SETTINGS` User dictionary settings, `android.settings.VOICE_INPUT_SETTINGS` Voice input settings (Android 4.4+), `android.settings.VPN_SETTINGS` VPN settings (Android 7+), `android.settings.VR_LISTENER_SETTINGS` VR listener settings (Android 7+), `android.settings.WEBVIEW_SETTINGS` WebView settings (Android 7+), `android.settings.WIFI_ADD_NETWORKS` Wi-Fi add networks (Android 11+), `android.settings.WIFI_IP_SETTINGS` Wi-Fi IP settings, `android.settings.WIFI_SETTINGS` Wi-Fi settings, `android.settings.WIRELESS_SETTINGS` Wireless settings, `android.settings.ZEN_MODE_PRIORITY_SETTINGS` Zen mode priority settings (Android 8+), `android.intent.action.DISMISS_ALARM` Dismiss alarm (Android 6+), `android.intent.action.DISMISS_TIMER` Dismiss timer (Android 9+), `android.intent.action.SET_ALARM` Set alarm, `android.intent.action.SET_TIMER` Set timer (Android 4.4+), `android.intent.action.SHOW_ALARMS` Show alarms (Android 4.4+), `android.intent.action.SHOW_TIMERS` Show timers (Android 8+), `android.intent.action.SNOOZE_ALARM` Snooze alarm (Android 6+), `android.bluetooth.adapter.action.REQUEST_ENABLE` Bluetooth request enable, `android.bluetooth.adapter.action.REQUEST_DISCOVERABLE` Bluetooth request discoverable, `android.intent.action.MEDIA_SEARCH` Media search, `android.media.action.IMAGE_CAPTURE` Image capture, `android.media.action.IMAGE_CAPTURE_SECURE` Image capture secure (Android 4.2+), `android.media.action.MEDIA_PLAY_FROM_SEARCH` Media play from search, `android.media.action.STILL_IMAGE_CAMERA` Still image camera, `android.media.action.STILL_IMAGE_CAMERA_SECURE` Still image camera secure (Android 4.2+), `android.media.action.TEXT_OPEN_FROM_SEARCH` Text open from search (Android 4.2+), `android.media.action.VIDEO_CAMERA` Video camera, `android.media.action.VIDEO_CAPTURE` Video capture, `android.media.action.VIDEO_PLAY_FROM_SEARCH` Video play from search (Android 4.2+), `android.provider.action.REVIEW` Review (Android 10+), `android.provider.action.REVIEW_SECURE` Review secure (Android 10+), `android.provider.MediaStore.RECORD_SOUND` Record sound, `android.os.storage.action.CLEAR_APP_CACHE` Clear app cache (Android 11+), `android.os.storage.action.MANAGE_STORAGE` Manage storage (Android 7.1+), `android.service.wallpaper.CHANGE_LIVE_WALLPAPER` Change live wallpaper (Android 4.1+), `android.service.wallpaper.CROP_AND_SET_WALLPAPER` Crop and set wallpaper (Android 4.4+), `android.service.wallpaper.LIVE_WALLPAPER_CHOOSER` Live wallpaper chooser, `android.net.wifi.PICK_WIFI_NETWORK` Pick Wi-Fi network, `android.net.wifi.action.REQUEST_SCAN_ALWAYS_AVAILABLE` Request scan always available (Android 4.3+) |
| `uri` | Data URI | text, number or '=expr' |
| `mimeType` | MIME type | text, number or '=expr' |
| `categories` | Category | one of: `android.intent.category.ACCESSIBILITY_SHORTCUT_TARGET` Accessibility shortcut target (Android 11+), `android.intent.category.ALTERNATIVE` Alternative, `android.intent.category.APP_BROWSER` App browser (Android 4.0.3+), `android.intent.category.APP_CALCULATOR` App calculator (Android 4.0.3+), `android.intent.category.APP_CALENDAR` App calendar (Android 4.0.3+), `android.intent.category.APP_CONTACTS` App contacts (Android 4.0.3+), `android.intent.category.APP_EMAIL` App e-mail, `android.intent.category.APP_FILES` App files (Android 10+), `android.intent.category.APP_GALLERY` App gallery (Android 4.0.3+), `android.intent.category.APP_MAPS` App maps (Android 4.0.3+), `android.intent.category.APP_MARKET` App market, `android.intent.category.APP_MESSAGING` App messaging (Android 4.0.3+), `android.intent.category.APP_MUSIC` App music (Android 4.0.3+), `android.intent.category.BROWSABLE` Browsable, `android.intent.category.CAR_DOCK` Car dock, `android.intent.category.CAR_MODE` Car mode, `android.intent.category.DEFAULT` Default, `android.intent.category.DESK_DOCK` Desk dock, `android.intent.category.DEVELOPMENT_PREFERENCE` Development preference, `android.intent.category.EMBED` Embed, `android.intent.category.FRAMEWORK_INSTRUMENTATION_TEST` Framework instrumentation test, `android.intent.category.HE_DESK_DOCK` Desk mode (high-end), `android.intent.category.HOME` Home, `android.intent.category.INFO` Info, `android.intent.category.LAUNCHER` Launcher, `android.intent.category.LEANBACK_LAUNCHER` Leanback launcher (Android 5+), `android.intent.category.LE_DESK_DOCK` Desk dock (low-end), `android.intent.category.MONKEY` Monkey, `android.intent.category.OPENABLE` Openable, `android.intent.category.PREFERENCE` Preference, `android.intent.category.SAMPLE_CODE` Sample code, `android.intent.category.SECONDARY_HOME` Secondary home (Android 10+), `android.intent.category.SELECTED_ALTERNATIVE` Selected alternative, `android.intent.category.TAB` Tab, `android.intent.category.TEST` Test, `android.intent.category.TYPED_OPENABLE` Typed open (Android 8+), `android.intent.category.UNIT_TEST` Unit test, `android.intent.category.VOICE` Voice (Android 6+), `android.intent.category.VR_HOME` VR home (Android 8+) |
| `varResolvedPackageName` | Resolved package | variable name (bare word) — output (output) |
| `varResolvedClassName` | Resolved activity class | variable name (bare word) — output (output) |
| `varDisplayName` | Display name | variable name (bare word) — output (output) |

#### Template

```yaml
- id: resolve_activity
  block: ResolveActivity
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 2=Maybe immediately, 1=When user picked
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  packageName:  # Package — app package name text, e.g. com.android.chrome
  className:  # Activity class — text, number or '=expr'
  action:  # Action — android.intent.action.ALL_APPS=All apps, android.intent.action.ANSWER=Answer, android.intent.action.APP_ERROR=App error, android.intent.action.ASSIST=Assist, android.intent.action.ATTACH_DATA=Attach data, android.intent.action.AUTO_REVOKE_PERMISSIONS=Auto revoke permissions (Android 11+), …
  uri:  # Data URI — text, number or '=expr'
  mimeType:  # MIME type — text, number or '=expr'
  categories:  # Category — android.intent.category.ACCESSIBILITY_SHORTCUT_TARGET=Accessibility shortcut target (Android 11+), android.intent.category.ALTERNATIVE=Alternative, android.intent.category.APP_BROWSER=App browser (Android 4.0.3+), android.intent.category.APP_CALCULATOR=App calculator (Android 4.0.3+), android.intent.category.APP_CALENDAR=App calendar (Android 4.0.3+), android.intent.category.APP_CONTACTS=App contacts (Android 4.0.3+), …
  varResolvedPackageName:  # Resolved package — variable name (bare word) — output
  varResolvedClassName:  # Resolved activity class — variable name (bare word) — output
  varDisplayName:  # Display name — variable name (bare word) — output
```

### ResolveReceiver

**Resolve receiver?** — Resolve an app receiver.  
Group: Apps · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/resolve_receiver.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `2` Maybe immediately, `1` When user picked; app default `1` |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `className` | Receiver class | text, number or '=expr' |
| `action` | Action | one of: `android.intent.action.AIRPLANE_MODE` Airplane mode, `android.intent.action.BATTERY_CHANGED` Battery changed, `android.intent.action.BATTERY_LOW` Battery low, `android.intent.action.BATTERY_OKAY` Battery okay, `android.intent.action.BOOT_COMPLETED` Boot completed, `android.intent.action.CAMERA_BUTTON` Camera button, `android.intent.action.CLOSE_SYSTEM_DIALOGS` Close system dialogs, `android.intent.action.CONFIGURATION_CHANGED` Configuration changed, `android.intent.action.DATE_CHANGED` Date changed, `android.intent.action.DEVICE_STORAGE_LOW` Device storage low, `android.intent.action.DEVICE_STORAGE_OK` Device storage OK, `android.intent.action.DOCK_EVENT` Dock event, `android.intent.action.DREAMING_STARTED` Dreaming started, `android.intent.action.DREAMING_STOPPED` Dreaming stopped, `android.intent.action.EXTERNAL_APPLICATIONS_AVAILABLE` External applications available, `android.intent.action.EXTERNAL_APPLICATIONS_UNAVAILABLE` External applications unavailable, `android.intent.action.GTALK_CONNECTED` GTalk connected, `android.intent.action.GTALK_DISCONNECTED` GTalk disconnected, `android.intent.action.HEADSET_PLUG` Headset plug, `android.intent.action.INPUT_METHOD_CHANGED` Input method changed, `android.intent.action.LOCALE_CHANGED` Locale changed, `android.intent.action.MANAGE_PACKAGE_STORAGE` Manage package storage, `android.intent.action.MEDIA_BAD_REMOVAL` Media bad removal, `android.intent.action.MEDIA_BUTTON` Media button, `android.intent.action.MEDIA_CHECKING` Media checking, `android.intent.action.MEDIA_EJECT` Media eject, `android.intent.action.MEDIA_MOUNTED` Media mounted, `android.intent.action.MEDIA_NOFS` No file-system, `android.intent.action.MEDIA_REMOVED` Media removed, `android.intent.action.MEDIA_SCANNER_FINISHED` Media scanner finished, `android.intent.action.MEDIA_SCANNER_SCAN_FILE` Media scanner scan file, `android.intent.action.MEDIA_SCANNER_STARTED` Media scanner started, `android.intent.action.MEDIA_SHARED` Media shared, `android.intent.action.MEDIA_UNMOUNTABLE` Media unmountable, `android.intent.action.MEDIA_UNMOUNTED` Media unmounted, `android.intent.action.MY_PACKAGE_REPLACED` My package replaced, `android.intent.action.NEW_OUTGOING_CALL` New outgoing call, `android.intent.action.PACKAGE_ADDED` Package added, `android.intent.action.PACKAGE_CHANGED` Package changed, `android.intent.action.PACKAGE_DATA_CLEARED` Package data cleared, `android.intent.action.PACKAGE_FIRST_LAUNCH` Package first launch, `android.intent.action.PACKAGE_FULLY_REMOVED` Package fully removed, `android.intent.action.PACKAGE_NEEDS_VERIFICATION` Package needs verification, `android.intent.action.PACKAGE_REMOVED` Package removed, `android.intent.action.PACKAGE_REPLACED` Package replaced, `android.intent.action.PACKAGE_RESTARTED` Package restarted, `android.intent.action.PACKAGE_VERIFIED` Package verified, `android.intent.action.ACTION_POWER_CONNECTED` Power connected, `android.intent.action.ACTION_POWER_DISCONNECTED` Power disconnected, `android.intent.action.PROVIDER_CHANGED` Provider changed, `android.intent.action.QUICK_CLOCK` Quick clock, `android.intent.action.REBOOT` Reboot, `android.intent.action.SCREEN_OFF` Screen off, `android.intent.action.SCREEN_ON` Screen on, `android.intent.action.ACTION_SHUTDOWN` Shutdown, `android.intent.action.TIMEZONE_CHANGED` Timezone changed, `android.intent.action.TIME_SET` Time set, `android.intent.action.TIME_TICK` Time tick, `android.intent.action.UID_REMOVED` UID removed, `android.intent.action.USER_BACKGROUND` User background, `android.intent.action.USER_FOREGROUND` User foreground, `android.intent.action.USER_PRESENT` User present, `android.intent.action.WALLPAPER_CHANGED` Wallpaper changed, `android.app.action.NEXT_ALARM_CLOCK_CHANGED` Next AlarmClock changed (Android 5+), `android.media.AUDIO_BECOMING_NOISY` Audio becoming noisy, `android.media.HDMI_AUDIO_PLUG` HDMI audio plug (Android 5+), `android.os.action.CHARGING` Charging (Android 6+), `android.os.action.DISCHARGING` Discharging (Android 6+), `android.bluetooth.device.action.BOND_STATE_CHANGED` Bond state changed, `android.bluetooth.device.action.PAIRING_REQUEST` Pairing request (Android 4.4+), `android.hardware.action.NEW_PICTURE` New picture, `android.hardware.action.NEW_VIDEO` New video, `android.net.conn.BACKGROUND_DATA_SETTING_CHANGED` Background data setting changed, `android.net.conn.CAPTIVE_PORTAL` Captive portal (Android 6+), `android.net.conn.RESTRICT_BACKGROUND_CHANGED` Restrict background changed (Android 7+), `android.net.conn.CONNECTIVITY_CHANGE` Connectivity change, `android.hardware.usb.action.USB_ACCESSORY_ATTACHED` USB accessory attached, `android.hardware.usb.action.USB_ACCESSORY_DETACHED` USB accessory detached, `android.hardware.usb.action.USB_DEVICE_ATTACHED` USB device attached, `android.hardware.usb.action.USB_DEVICE_DETACHED` USB device detached, `android.net.wifi.action.WIFI_NETWORK_SUGGESTION_POST_CONNECTION` Wi-Fi network suggestion post connection (Android 10+), `android.net.wifi.action.WIFI_SCAN_AVAILABILITY_CHANGED` Wi-Fi scan availability changed (Android 11+), `com.llamalab.automate.intent.action.SERVICE_STARTED` Automate service started |
| `uri` | Data URI | text, number or '=expr' |
| `mimeType` | MIME type | text, number or '=expr' |
| `categories` | Category | text, number or '=expr' |
| `varResolvedPackageName` | Resolved package | variable name (bare word) — output (output) |
| `varResolvedClassName` | Resolved receiver class | variable name (bare word) — output (output) |
| `varDisplayName` | Display name | variable name (bare word) — output (output) |

#### Template

```yaml
- id: resolve_receiver
  block: ResolveReceiver
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 2=Maybe immediately, 1=When user picked
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  packageName:  # Package — app package name text, e.g. com.android.chrome
  className:  # Receiver class — text, number or '=expr'
  action:  # Action — android.intent.action.AIRPLANE_MODE=Airplane mode, android.intent.action.BATTERY_CHANGED=Battery changed, android.intent.action.BATTERY_LOW=Battery low, android.intent.action.BATTERY_OKAY=Battery okay, android.intent.action.BOOT_COMPLETED=Boot completed, android.intent.action.CAMERA_BUTTON=Camera button, …
  uri:  # Data URI — text, number or '=expr'
  mimeType:  # MIME type — text, number or '=expr'
  categories:  # Category — text, number or '=expr'
  varResolvedPackageName:  # Resolved package — variable name (bare word) — output
  varResolvedClassName:  # Resolved receiver class — variable name (bare word) — output
  varDisplayName:  # Display name — variable name (bare word) — output
```

### ResolveService

**Resolve service?** — Resolve an app service.  
Group: Apps · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/resolve_service.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `2` Maybe immediately, `1` When user picked; app default `1` |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `className` | Service class | text, number or '=expr' |
| `action` | Action | text, number or '=expr' |
| `uri` | Data URI | text, number or '=expr' |
| `mimeType` | MIME type | text, number or '=expr' |
| `categories` | Category | text, number or '=expr' |
| `varResolvedPackageName` | Resolved package | variable name (bare word) — output (output) |
| `varResolvedClassName` | Resolved service class | variable name (bare word) — output (output) |
| `varDisplayName` | Display name | variable name (bare word) — output (output) |

#### Template

```yaml
- id: resolve_service
  block: ResolveService
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 2=Maybe immediately, 1=When user picked
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  packageName:  # Package — app package name text, e.g. com.android.chrome
  className:  # Service class — text, number or '=expr'
  action:  # Action — text, number or '=expr'
  uri:  # Data URI — text, number or '=expr'
  mimeType:  # MIME type — text, number or '=expr'
  categories:  # Category — text, number or '=expr'
  varResolvedPackageName:  # Resolved package — variable name (bare word) — output
  varResolvedClassName:  # Resolved service class — variable name (bare word) — output
  varDisplayName:  # Display name — variable name (bare word) — output
```

### ServiceStart

**Service start** — Start an app service.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/service_start.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `className` | Service class | text, number or '=expr' |
| `action` | Action | text, number or '=expr' |
| `uri` | Data URI | text, number or '=expr' |
| `mimeType` | MIME type | text, number or '=expr' |
| `categories` | Category | text, number or '=expr' |
| `extras` | Extras | text, number or '=expr' |
| `flags` | Flags | one of: `0x1` Grant URI read permission, `0x2` Grant URI write permission, `0x4` From background, `0x10` Exclude stopped packages, `0x40` Grant persistent URI permission (Android 4.4+), `0x80` Grant prefix URI permission (Android 5+) |
| `foreground` | Foreground (Android 8+) | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: service_start
  block: ServiceStart
  onComplete: <next block id>  # OK — next block after this action
  packageName:  # Package — app package name text, e.g. com.android.chrome
  className:  # Service class — text, number or '=expr'
  action:  # Action — text, number or '=expr'
  uri:  # Data URI — text, number or '=expr'
  mimeType:  # MIME type — text, number or '=expr'
  categories:  # Category — text, number or '=expr'
  extras:  # Extras — text, number or '=expr'
  flags:  # Flags — 0x1=Grant URI read permission, 0x2=Grant URI write permission, 0x4=From background, 0x10=Exclude stopped packages, 0x40=Grant persistent URI permission (Android 4.4+), 0x80=Grant prefix URI permission (Android 5+)
  foreground:  # Foreground (Android 8+) — true/false (stored as 1/0) or '=expr'
```

### ShellCommand

**Shell command** — Execute a shell command.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/shell_command.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `command` | Command line | text, number or '=expr' |
| `workDir` | Working directory | file path text or '=expr' |
| `varStdout` | Standard output text | variable name (bare word) — output (output) |
| `varStderr` | Standard error text | variable name (bare word) — output (output) |
| `varExitCode` | Exit code | variable name (bare word) — output (output) |

#### Template

```yaml
- id: shell_command
  block: ShellCommand
  onComplete: <next block id>  # OK — next block after this action
  command:  # Command line — text, number or '=expr'
  workDir:  # Working directory — file path text or '=expr'
  varStdout:  # Standard output text — variable name (bare word) — output
  varStderr:  # Standard error text — variable name (bare word) — output
  varExitCode:  # Exit code — variable name (bare word) — output
```

### ShellCommandPrivileged

**Shell command privileged** — Execute a shell command as privileged user.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/shell_command_privileged.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `command` | Command line | text, number or '=expr' |
| `workDir` | Working directory | file path text or '=expr' |
| `varStdout` | Standard output text | variable name (bare word) — output (output) |
| `varStderr` | Standard error text | variable name (bare word) — output (output) |
| `varExitCode` | Exit code | variable name (bare word) — output (output) |

#### Template

```yaml
- id: shell_command_privileged
  block: ShellCommandPrivileged
  onComplete: <next block id>  # OK — next block after this action
  command:  # Command line — text, number or '=expr'
  workDir:  # Working directory — file path text or '=expr'
  varStdout:  # Standard output text — variable name (bare word) — output
  varStderr:  # Standard error text — variable name (bare word) — output
  varExitCode:  # Exit code — variable name (bare word) — output
```

### ShellCommandSuperuser

**Shell command superuser** — Execute a shell command as superuser (root).  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/shell_command_superuser.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `command` | Command line | text, number or '=expr' |
| `workDir` | Working directory | file path text or '=expr' |
| `varStdout` | Standard output text | variable name (bare word) — output (output) |
| `varStderr` | Standard error text | variable name (bare word) — output (output) |
| `varExitCode` | Exit code | variable name (bare word) — output (output) |

#### Template

```yaml
- id: shell_command_superuser
  block: ShellCommandSuperuser
  onComplete: <next block id>  # OK — next block after this action
  command:  # Command line — text, number or '=expr'
  workDir:  # Working directory — file path text or '=expr'
  varStdout:  # Standard output text — variable name (bare word) — output
  varStderr:  # Standard error text — variable name (bare word) — output
  varExitCode:  # Exit code — variable name (bare word) — output
```

### ShortcutPin

**App shortcut install** — Install/pin an app shortcut on the launcher home screen.  
Group: Apps · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/shortcut_pin.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `className` | Activity class | text, number or '=expr' |
| `action` | Action | one of: `android.intent.action.ALL_APPS` All apps, `android.intent.action.ANSWER` Answer, `android.intent.action.APP_ERROR` App error, `android.intent.action.ASSIST` Assist, `android.intent.action.ATTACH_DATA` Attach data, `android.intent.action.AUTO_REVOKE_PERMISSIONS` Auto revoke permissions (Android 11+), `android.intent.action.BUG_REPORT` Bug report, `android.intent.action.CHOOSER` Chooser, `android.intent.action.CREATE_DOCUMENT` Create document (Android 4.4+), `android.intent.action.CREATE_REMINDER` Create reminder (Android 11+), `android.intent.action.CREATE_SHORTCUT` Create shortcut, `android.intent.action.DEFINE` Define (Android 10+), `android.intent.action.DELETE` Delete, `android.intent.action.DIAL` Dial, `android.intent.action.EDIT` Edit, `android.intent.action.GET_CONTENT` Get content, `android.intent.action.INSERT` Insert, `android.intent.action.INSERT_OR_EDIT` Insert or edit, `android.intent.action.INSTALL_PACKAGE` Install package, `com.llamalab.automate.intent.action.INSTALL_PACKAGE` Install package workaround, `android.intent.action.MAIN` Main, `android.intent.action.MANAGE_NETWORK_USAGE` Manage network usage, `android.intent.action.OPEN_DOCUMENT` Open document (Android 4.4.+), `android.intent.action.OPEN_DOCUMENT_TREE` Open document tree (Android 5+), `android.intent.action.PASTE` Paste, `android.intent.action.PICK` Pick, `android.intent.action.PICK_ACTIVITY` Pick activity, `android.intent.action.POWER_USAGE_SUMMARY` Power usage summary, `android.intent.action.QUICK_VIEW` Quick view (Android 7+), `android.intent.action.RUN` Run, `android.intent.action.SAFETY_CENTER` Safety center (Android 13+), `android.intent.action.SEARCH` Search, `android.intent.action.SEARCH_LONG_PRESS` Search long press, `android.intent.action.SEND` Send, `android.intent.action.SENDTO` Send to, `android.intent.action.SEND_MULTIPLE` Send multiple, `android.intent.action.SET_WALLPAPER` Set wallpaper, `android.intent.action.SHOW_APP_INFO` Show app info (Android 7+), `android.intent.action.SHOW_WORK_APPS` Show work apps (Android 13+), `android.intent.action.SYNC` Sync, `android.intent.action.SYSTEM_TUTORIAL` System tutorial, `android.intent.action.TRANSLATE` Translate (Android 10+), `android.intent.action.UNINSTALL_PACKAGE` Uninstall package, `android.intent.action.VIEW` View, `android.intent.action.VIEW_LOCUS` View locus (Android 11+), `android.intent.action.VOICE_COMMAND` Voice command, `android.intent.action.WEB_SEARCH` Web search, `android.settings.ACCESSIBILITY_SETTINGS` Accessibility settings, `android.settings.ADD_ACCOUNT_SETTINGS` Add account settings, `android.settings.ADVANCED_MEMORY_PROTECTION_SETTINGS` Advanced_memory protection settings (Android 14+), `android.settings.AIRPLANE_MODE_SETTINGS` Airplane mode settings, `android.settings.ALL_APPS_NOTIFICATION_SETTINGS` All apps notification settings (Android 13+), `android.settings.APN_SETTINGS` APN settings, `android.settings.APPLICATION_DETAILS_SETTINGS` Application details settings, `android.settings.APPLICATION_DEVELOPMENT_SETTINGS` Application development settings, `android.settings.APPLICATION_SETTINGS` Application settings, `android.settings.APP_LOCALE_SETTINGS` App locale settings (Android 13+), `android.settings.APP_NOTIFICATION_BUBBLE_SETTINGS` App notification bubble settings (Android 10+), `android.settings.APP_NOTIFICATION_SETTINGS` App notification settings (Android 8+), `android.settings.APP_OPEN_BY_DEFAULT_SETTINGS` App open by default settings (Android 12+), `android.settings.APP_SEARCH_SETTINGS` App search settings (Android 10+), `android.settings.action.APP_USAGE_SETTINGS` App usage settings (Android 10+), `android.settings.AUTO_ROTATE_SETTINGS` Auto rotate settings (Android 12+), `android.settings.BATTERY_SAVER_SETTINGS` Battery saver settings (Android 5.1+), `android.settings.BIOMETRIC_ENROLL` Biometric enroll (Android 11+), `android.settings.BLUETOOTH_SETTINGS` Bluetooth settings, `android.settings.CAPTIONING_SETTINGS` Captioning settings (Android 4.4+), `android.settings.CAST_SETTINGS` Cast settings (Android 5+), `android.settings.CHANNEL_NOTIFICATION_SETTINGS` Channel notification settings (Android 8+), `android.settings.ACTION_CONDITION_PROVIDER_SETTINGS` Condition provider settings (Android 11+), `android.settings.DATA_ROAMING_SETTINGS` Data roaming settings, `android.settings.DATE_SETTINGS` Date settings, `android.settings.DEVICE_INFO_SETTINGS` Device info settings, `android.settings.DISPLAY_SETTINGS` Display settings, `android.settings.DREAM_SETTINGS` Dream settings (Android 4.3+), `android.settings.HARD_KEYBOARD_SETTINGS` Hard keyboard setting (Android 7+), `android.settings.HOME_SETTINGS` Home settings (Android 4.4+), `android.settings.IGNORE_BACKGROUND_DATA_RESTRICTIONS_SETTINGS` Ignore background data restrictions settings (Android 7+), `android.settings.IGNORE_BATTERY_OPTIMIZATION_SETTINGS` Ignore battery optimization settings (Android 6+), `android.settings.INPUT_METHOD_SETTINGS` Input method settings, `android.settings.INPUT_METHOD_SUBTYPE_SETTINGS` Input method subtype settings, `android.settings.INTERNAL_STORAGE_SETTINGS` Internal storage settings, `android.settings.LOCALE_SETTINGS` Locale settings, `android.settings.LOCATION_SOURCE_SETTINGS` Location source settings, `android.settings.MANAGE_ALL_APPLICATIONS_SETTINGS` Manage all applications settings, `android.settings.MANAGE_ALL_FILES_ACCESS_PERMISSION` Manage all files access permission (Android 11+), `android.settings.MANAGE_ALL_SIM_PROFILES_SETTINGS` Manage all SIM profiles settings (Android 12+), `android.settings.MANAGE_APPLICATIONS_SETTINGS` Manage applications settings, `android.settings.MANAGE_APP_ALL_FILES_ACCESS_PERMISSION` Manage app all files access permission (Android 11+), `android.settings.MANAGE_APP_USE_FULL_SCREEN_INTENT` Manage app use full screen intent (Android 14+), `android.settings.MANAGE_DEFAULT_APPS_SETTINGS` Manage default apps settings (Android 7+), `android.settings.action.MANAGE_OVERLAY_PERMISSION` Manage overlay permission (Android 6+), `android.settings.MANAGE_SUPERVISOR_RESTRICTED_SETTING` Manage supervisor restricted setting (Android 13+), `android.settings.MANAGE_UNKNOWN_APP_SOURCES` Manage unknown app sources (Android 8+), `android.settings.action.MANAGE_WRITE_SETTINGS` Manage write settings (Android 6+), `android.settings.MEMORY_CARD_SETTINGS` Memory card settings, `android.settings.NETWORK_OPERATOR_SETTINGS` Network operator settings, `android.settings.NFCSHARING_SETTINGS` NFC Sharing settings, `android.settings.NFC_PAYMENT_SETTINGS` NFC payment settings (Android 4.4+), `android.settings.NFC_SETTINGS` NFC settings (Android 4.1+), `android.settings.NIGHT_DISPLAY_SETTINGS` Night display settings (Android 8+), `android.settings.NOTIFICATION_ASSISTANT_SETTINGS` Notification assistant settings (Android 10+), `android.settings.NOTIFICATION_LISTENER_DETAIL_SETTINGS` Notification listener detail settings (Android 11+), `android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS` Notification listener settings (Android 5.1+), `android.settings.NOTIFICATION_POLICY_ACCESS_SETTINGS` Notification policy access settings (Android 6+), `android.settings.ACTION_PRINT_SETTINGS` Print settings (Android 4.4+), `android.settings.PRIVACY_SETTINGS` Privacy settings, `android.settings.PROCESS_WIFI_EASY_CONNECT_URI` Process Wi-Fi Easy Connect URI (Android 10+), `android.settings.QUICK_ACCESS_WALLET_SETTINGS` Quick Access Wallet settings (Android 11+), `android.settings.QUICK_LAUNCH_SETTINGS` Quick launch settings, `android.settings.REGIONAL_PREFERENCES_SETTINGS` Regional preferences settings (Android 14+), `android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` Request ignore battery optimizations (Android 6+), `android.settings.REQUEST_MANAGE_MEDIA` Request manage media (Android 12+), `android.settings.REQUEST_SCHEDULE_EXACT_ALARM` Request schedule exact alarm (Android 12+), `android.settings.REQUEST_SET_AUTOFILL_SERVICE` Request set Autofill service (Android 8+), `android.search.action.SEARCH_SETTINGS` Search settings, `android.settings.SECURITY_SETTINGS` Security settings, `android.settings.SETTINGS` Settings, `android.settings.SHOW_REGULATORY_INFO` Show regulatory info (Android 4.4+), `android.settings.SHOW_WORK_POLICY_INFO` Show Work Policy info (Android 11+), `android.settings.SOUND_SETTINGS` Sound settings, `android.settings.SYNC_SETTINGS` Sync settings, `android.settings.USAGE_ACCESS_SETTINGS` Usage access settings (Android 4.4+), `android.settings.USER_DICTIONARY_SETTINGS` User dictionary settings, `android.settings.VOICE_INPUT_SETTINGS` Voice input settings (Android 4.4+), `android.settings.VPN_SETTINGS` VPN settings (Android 7+), `android.settings.VR_LISTENER_SETTINGS` VR listener settings (Android 7+), `android.settings.WEBVIEW_SETTINGS` WebView settings (Android 7+), `android.settings.WIFI_ADD_NETWORKS` Wi-Fi add networks (Android 11+), `android.settings.WIFI_IP_SETTINGS` Wi-Fi IP settings, `android.settings.WIFI_SETTINGS` Wi-Fi settings, `android.settings.WIRELESS_SETTINGS` Wireless settings, `android.settings.ZEN_MODE_PRIORITY_SETTINGS` Zen mode priority settings (Android 8+), `android.intent.action.DISMISS_ALARM` Dismiss alarm (Android 6+), `android.intent.action.DISMISS_TIMER` Dismiss timer (Android 9+), `android.intent.action.SET_ALARM` Set alarm, `android.intent.action.SET_TIMER` Set timer (Android 4.4+), `android.intent.action.SHOW_ALARMS` Show alarms (Android 4.4+), `android.intent.action.SHOW_TIMERS` Show timers (Android 8+), `android.intent.action.SNOOZE_ALARM` Snooze alarm (Android 6+), `android.bluetooth.adapter.action.REQUEST_ENABLE` Bluetooth request enable, `android.bluetooth.adapter.action.REQUEST_DISCOVERABLE` Bluetooth request discoverable, `android.intent.action.MEDIA_SEARCH` Media search, `android.media.action.IMAGE_CAPTURE` Image capture, `android.media.action.IMAGE_CAPTURE_SECURE` Image capture secure (Android 4.2+), `android.media.action.MEDIA_PLAY_FROM_SEARCH` Media play from search, `android.media.action.STILL_IMAGE_CAMERA` Still image camera, `android.media.action.STILL_IMAGE_CAMERA_SECURE` Still image camera secure (Android 4.2+), `android.media.action.TEXT_OPEN_FROM_SEARCH` Text open from search (Android 4.2+), `android.media.action.VIDEO_CAMERA` Video camera, `android.media.action.VIDEO_CAPTURE` Video capture, `android.media.action.VIDEO_PLAY_FROM_SEARCH` Video play from search (Android 4.2+), `android.provider.action.REVIEW` Review (Android 10+), `android.provider.action.REVIEW_SECURE` Review secure (Android 10+), `android.provider.MediaStore.RECORD_SOUND` Record sound, `android.os.storage.action.CLEAR_APP_CACHE` Clear app cache (Android 11+), `android.os.storage.action.MANAGE_STORAGE` Manage storage (Android 7.1+), `android.service.wallpaper.CHANGE_LIVE_WALLPAPER` Change live wallpaper (Android 4.1+), `android.service.wallpaper.CROP_AND_SET_WALLPAPER` Crop and set wallpaper (Android 4.4+), `android.service.wallpaper.LIVE_WALLPAPER_CHOOSER` Live wallpaper chooser, `android.net.wifi.PICK_WIFI_NETWORK` Pick Wi-Fi network, `android.net.wifi.action.REQUEST_SCAN_ALWAYS_AVAILABLE` Request scan always available (Android 4.3+) |
| `uri` | Data URI | text, number or '=expr' |
| `mimeType` | MIME type | text, number or '=expr' |
| `categories` | Category | one of: `android.intent.category.ACCESSIBILITY_SHORTCUT_TARGET` Accessibility shortcut target (Android 11+), `android.intent.category.ALTERNATIVE` Alternative, `android.intent.category.APP_BROWSER` App browser (Android 4.0.3+), `android.intent.category.APP_CALCULATOR` App calculator (Android 4.0.3+), `android.intent.category.APP_CALENDAR` App calendar (Android 4.0.3+), `android.intent.category.APP_CONTACTS` App contacts (Android 4.0.3+), `android.intent.category.APP_EMAIL` App e-mail, `android.intent.category.APP_FILES` App files (Android 10+), `android.intent.category.APP_GALLERY` App gallery (Android 4.0.3+), `android.intent.category.APP_MAPS` App maps (Android 4.0.3+), `android.intent.category.APP_MARKET` App market, `android.intent.category.APP_MESSAGING` App messaging (Android 4.0.3+), `android.intent.category.APP_MUSIC` App music (Android 4.0.3+), `android.intent.category.BROWSABLE` Browsable, `android.intent.category.CAR_DOCK` Car dock, `android.intent.category.CAR_MODE` Car mode, `android.intent.category.DEFAULT` Default, `android.intent.category.DESK_DOCK` Desk dock, `android.intent.category.DEVELOPMENT_PREFERENCE` Development preference, `android.intent.category.EMBED` Embed, `android.intent.category.FRAMEWORK_INSTRUMENTATION_TEST` Framework instrumentation test, `android.intent.category.HE_DESK_DOCK` Desk mode (high-end), `android.intent.category.HOME` Home, `android.intent.category.INFO` Info, `android.intent.category.LAUNCHER` Launcher, `android.intent.category.LEANBACK_LAUNCHER` Leanback launcher (Android 5+), `android.intent.category.LE_DESK_DOCK` Desk dock (low-end), `android.intent.category.MONKEY` Monkey, `android.intent.category.OPENABLE` Openable, `android.intent.category.PREFERENCE` Preference, `android.intent.category.SAMPLE_CODE` Sample code, `android.intent.category.SECONDARY_HOME` Secondary home (Android 10+), `android.intent.category.SELECTED_ALTERNATIVE` Selected alternative, `android.intent.category.TAB` Tab, `android.intent.category.TEST` Test, `android.intent.category.TYPED_OPENABLE` Typed open (Android 8+), `android.intent.category.UNIT_TEST` Unit test, `android.intent.category.VOICE` Voice (Android 6+), `android.intent.category.VR_HOME` VR home (Android 8+) |
| `extras` | Extras | text, number or '=expr' |
| `flags` | Flags | one of: `0x1` Grant URI read permission, `0x2` Grant URI write permission, `0x4` From background, `0x10` Exclude stopped packages, `0x40` Grant persistent URI permission (Android 4.4+), `0x80` Grant prefix URI permission (Android 5+), `0x200` Require default (Android 11+), `0x400` Require non-browser (Android 11+), `0x1000` Launch adjacent (Android 7+), `0x2000` Retain in recents (Android 5+), `0x4000` Task on home, `0x8000` Clear task, `0x10000` No animation, `0x20000` Reorder to front, `0x80000` New document (Android 5+), `0x200000` Reset task if needed, `0x800000` Exclude from recents, `0x4000000` Clear top, `0x8000000` Multiple task, `0x10000000` New task, `0x20000000` Single top, `0x40000000` No history |
| `label` | Label | text, number or '=expr' |
| `iconUri` | Icon | text, number or '=expr' |
| `iconStyle` | Style icon | true/false (stored as 1/0) or '=expr' |
| `varShortcutId` | Shortcut id (Android 8+) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: shortcut_pin
  block: ShortcutPin
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  packageName:  # Package — app package name text, e.g. com.android.chrome
  className:  # Activity class — text, number or '=expr'
  action:  # Action — android.intent.action.ALL_APPS=All apps, android.intent.action.ANSWER=Answer, android.intent.action.APP_ERROR=App error, android.intent.action.ASSIST=Assist, android.intent.action.ATTACH_DATA=Attach data, android.intent.action.AUTO_REVOKE_PERMISSIONS=Auto revoke permissions (Android 11+), …
  uri:  # Data URI — text, number or '=expr'
  mimeType:  # MIME type — text, number or '=expr'
  categories:  # Category — android.intent.category.ACCESSIBILITY_SHORTCUT_TARGET=Accessibility shortcut target (Android 11+), android.intent.category.ALTERNATIVE=Alternative, android.intent.category.APP_BROWSER=App browser (Android 4.0.3+), android.intent.category.APP_CALCULATOR=App calculator (Android 4.0.3+), android.intent.category.APP_CALENDAR=App calendar (Android 4.0.3+), android.intent.category.APP_CONTACTS=App contacts (Android 4.0.3+), …
  extras:  # Extras — text, number or '=expr'
  flags:  # Flags — 0x1=Grant URI read permission, 0x2=Grant URI write permission, 0x4=From background, 0x10=Exclude stopped packages, 0x40=Grant persistent URI permission (Android 4.4+), 0x80=Grant prefix URI permission (Android 5+), …
  label:  # Label — text, number or '=expr'
  iconUri:  # Icon — text, number or '=expr'
  iconStyle:  # Style icon — true/false (stored as 1/0) or '=expr'
  varShortcutId:  # Shortcut id (Android 8+) — variable name (bare word) — output
```

### ShortcutStart

**App shortcut start** — Start an app from a shortcut.  
Group: Apps · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/shortcut_start.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `intent` |  | parcel |
| `label` |  | text |

#### Template

```yaml
- id: shortcut_start
  block: ShortcutStart
  onComplete: <next block id>  # OK — next block after this action
  intent:  #  — parcel
  label:  #  — text
```

### ShortcutUpdate

**App shortcut update** — Update a previously installed/pinned an app shortcut.  
Group: Apps · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/shortcut_update.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `className` | Activity class | text, number or '=expr' |
| `action` | Action | one of: `android.intent.action.ALL_APPS` All apps, `android.intent.action.ANSWER` Answer, `android.intent.action.APP_ERROR` App error, `android.intent.action.ASSIST` Assist, `android.intent.action.ATTACH_DATA` Attach data, `android.intent.action.AUTO_REVOKE_PERMISSIONS` Auto revoke permissions (Android 11+), `android.intent.action.BUG_REPORT` Bug report, `android.intent.action.CHOOSER` Chooser, `android.intent.action.CREATE_DOCUMENT` Create document (Android 4.4+), `android.intent.action.CREATE_REMINDER` Create reminder (Android 11+), `android.intent.action.CREATE_SHORTCUT` Create shortcut, `android.intent.action.DEFINE` Define (Android 10+), `android.intent.action.DELETE` Delete, `android.intent.action.DIAL` Dial, `android.intent.action.EDIT` Edit, `android.intent.action.GET_CONTENT` Get content, `android.intent.action.INSERT` Insert, `android.intent.action.INSERT_OR_EDIT` Insert or edit, `android.intent.action.INSTALL_PACKAGE` Install package, `com.llamalab.automate.intent.action.INSTALL_PACKAGE` Install package workaround, `android.intent.action.MAIN` Main, `android.intent.action.MANAGE_NETWORK_USAGE` Manage network usage, `android.intent.action.OPEN_DOCUMENT` Open document (Android 4.4.+), `android.intent.action.OPEN_DOCUMENT_TREE` Open document tree (Android 5+), `android.intent.action.PASTE` Paste, `android.intent.action.PICK` Pick, `android.intent.action.PICK_ACTIVITY` Pick activity, `android.intent.action.POWER_USAGE_SUMMARY` Power usage summary, `android.intent.action.QUICK_VIEW` Quick view (Android 7+), `android.intent.action.RUN` Run, `android.intent.action.SAFETY_CENTER` Safety center (Android 13+), `android.intent.action.SEARCH` Search, `android.intent.action.SEARCH_LONG_PRESS` Search long press, `android.intent.action.SEND` Send, `android.intent.action.SENDTO` Send to, `android.intent.action.SEND_MULTIPLE` Send multiple, `android.intent.action.SET_WALLPAPER` Set wallpaper, `android.intent.action.SHOW_APP_INFO` Show app info (Android 7+), `android.intent.action.SHOW_WORK_APPS` Show work apps (Android 13+), `android.intent.action.SYNC` Sync, `android.intent.action.SYSTEM_TUTORIAL` System tutorial, `android.intent.action.TRANSLATE` Translate (Android 10+), `android.intent.action.UNINSTALL_PACKAGE` Uninstall package, `android.intent.action.VIEW` View, `android.intent.action.VIEW_LOCUS` View locus (Android 11+), `android.intent.action.VOICE_COMMAND` Voice command, `android.intent.action.WEB_SEARCH` Web search, `android.settings.ACCESSIBILITY_SETTINGS` Accessibility settings, `android.settings.ADD_ACCOUNT_SETTINGS` Add account settings, `android.settings.ADVANCED_MEMORY_PROTECTION_SETTINGS` Advanced_memory protection settings (Android 14+), `android.settings.AIRPLANE_MODE_SETTINGS` Airplane mode settings, `android.settings.ALL_APPS_NOTIFICATION_SETTINGS` All apps notification settings (Android 13+), `android.settings.APN_SETTINGS` APN settings, `android.settings.APPLICATION_DETAILS_SETTINGS` Application details settings, `android.settings.APPLICATION_DEVELOPMENT_SETTINGS` Application development settings, `android.settings.APPLICATION_SETTINGS` Application settings, `android.settings.APP_LOCALE_SETTINGS` App locale settings (Android 13+), `android.settings.APP_NOTIFICATION_BUBBLE_SETTINGS` App notification bubble settings (Android 10+), `android.settings.APP_NOTIFICATION_SETTINGS` App notification settings (Android 8+), `android.settings.APP_OPEN_BY_DEFAULT_SETTINGS` App open by default settings (Android 12+), `android.settings.APP_SEARCH_SETTINGS` App search settings (Android 10+), `android.settings.action.APP_USAGE_SETTINGS` App usage settings (Android 10+), `android.settings.AUTO_ROTATE_SETTINGS` Auto rotate settings (Android 12+), `android.settings.BATTERY_SAVER_SETTINGS` Battery saver settings (Android 5.1+), `android.settings.BIOMETRIC_ENROLL` Biometric enroll (Android 11+), `android.settings.BLUETOOTH_SETTINGS` Bluetooth settings, `android.settings.CAPTIONING_SETTINGS` Captioning settings (Android 4.4+), `android.settings.CAST_SETTINGS` Cast settings (Android 5+), `android.settings.CHANNEL_NOTIFICATION_SETTINGS` Channel notification settings (Android 8+), `android.settings.ACTION_CONDITION_PROVIDER_SETTINGS` Condition provider settings (Android 11+), `android.settings.DATA_ROAMING_SETTINGS` Data roaming settings, `android.settings.DATE_SETTINGS` Date settings, `android.settings.DEVICE_INFO_SETTINGS` Device info settings, `android.settings.DISPLAY_SETTINGS` Display settings, `android.settings.DREAM_SETTINGS` Dream settings (Android 4.3+), `android.settings.HARD_KEYBOARD_SETTINGS` Hard keyboard setting (Android 7+), `android.settings.HOME_SETTINGS` Home settings (Android 4.4+), `android.settings.IGNORE_BACKGROUND_DATA_RESTRICTIONS_SETTINGS` Ignore background data restrictions settings (Android 7+), `android.settings.IGNORE_BATTERY_OPTIMIZATION_SETTINGS` Ignore battery optimization settings (Android 6+), `android.settings.INPUT_METHOD_SETTINGS` Input method settings, `android.settings.INPUT_METHOD_SUBTYPE_SETTINGS` Input method subtype settings, `android.settings.INTERNAL_STORAGE_SETTINGS` Internal storage settings, `android.settings.LOCALE_SETTINGS` Locale settings, `android.settings.LOCATION_SOURCE_SETTINGS` Location source settings, `android.settings.MANAGE_ALL_APPLICATIONS_SETTINGS` Manage all applications settings, `android.settings.MANAGE_ALL_FILES_ACCESS_PERMISSION` Manage all files access permission (Android 11+), `android.settings.MANAGE_ALL_SIM_PROFILES_SETTINGS` Manage all SIM profiles settings (Android 12+), `android.settings.MANAGE_APPLICATIONS_SETTINGS` Manage applications settings, `android.settings.MANAGE_APP_ALL_FILES_ACCESS_PERMISSION` Manage app all files access permission (Android 11+), `android.settings.MANAGE_APP_USE_FULL_SCREEN_INTENT` Manage app use full screen intent (Android 14+), `android.settings.MANAGE_DEFAULT_APPS_SETTINGS` Manage default apps settings (Android 7+), `android.settings.action.MANAGE_OVERLAY_PERMISSION` Manage overlay permission (Android 6+), `android.settings.MANAGE_SUPERVISOR_RESTRICTED_SETTING` Manage supervisor restricted setting (Android 13+), `android.settings.MANAGE_UNKNOWN_APP_SOURCES` Manage unknown app sources (Android 8+), `android.settings.action.MANAGE_WRITE_SETTINGS` Manage write settings (Android 6+), `android.settings.MEMORY_CARD_SETTINGS` Memory card settings, `android.settings.NETWORK_OPERATOR_SETTINGS` Network operator settings, `android.settings.NFCSHARING_SETTINGS` NFC Sharing settings, `android.settings.NFC_PAYMENT_SETTINGS` NFC payment settings (Android 4.4+), `android.settings.NFC_SETTINGS` NFC settings (Android 4.1+), `android.settings.NIGHT_DISPLAY_SETTINGS` Night display settings (Android 8+), `android.settings.NOTIFICATION_ASSISTANT_SETTINGS` Notification assistant settings (Android 10+), `android.settings.NOTIFICATION_LISTENER_DETAIL_SETTINGS` Notification listener detail settings (Android 11+), `android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS` Notification listener settings (Android 5.1+), `android.settings.NOTIFICATION_POLICY_ACCESS_SETTINGS` Notification policy access settings (Android 6+), `android.settings.ACTION_PRINT_SETTINGS` Print settings (Android 4.4+), `android.settings.PRIVACY_SETTINGS` Privacy settings, `android.settings.PROCESS_WIFI_EASY_CONNECT_URI` Process Wi-Fi Easy Connect URI (Android 10+), `android.settings.QUICK_ACCESS_WALLET_SETTINGS` Quick Access Wallet settings (Android 11+), `android.settings.QUICK_LAUNCH_SETTINGS` Quick launch settings, `android.settings.REGIONAL_PREFERENCES_SETTINGS` Regional preferences settings (Android 14+), `android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` Request ignore battery optimizations (Android 6+), `android.settings.REQUEST_MANAGE_MEDIA` Request manage media (Android 12+), `android.settings.REQUEST_SCHEDULE_EXACT_ALARM` Request schedule exact alarm (Android 12+), `android.settings.REQUEST_SET_AUTOFILL_SERVICE` Request set Autofill service (Android 8+), `android.search.action.SEARCH_SETTINGS` Search settings, `android.settings.SECURITY_SETTINGS` Security settings, `android.settings.SETTINGS` Settings, `android.settings.SHOW_REGULATORY_INFO` Show regulatory info (Android 4.4+), `android.settings.SHOW_WORK_POLICY_INFO` Show Work Policy info (Android 11+), `android.settings.SOUND_SETTINGS` Sound settings, `android.settings.SYNC_SETTINGS` Sync settings, `android.settings.USAGE_ACCESS_SETTINGS` Usage access settings (Android 4.4+), `android.settings.USER_DICTIONARY_SETTINGS` User dictionary settings, `android.settings.VOICE_INPUT_SETTINGS` Voice input settings (Android 4.4+), `android.settings.VPN_SETTINGS` VPN settings (Android 7+), `android.settings.VR_LISTENER_SETTINGS` VR listener settings (Android 7+), `android.settings.WEBVIEW_SETTINGS` WebView settings (Android 7+), `android.settings.WIFI_ADD_NETWORKS` Wi-Fi add networks (Android 11+), `android.settings.WIFI_IP_SETTINGS` Wi-Fi IP settings, `android.settings.WIFI_SETTINGS` Wi-Fi settings, `android.settings.WIRELESS_SETTINGS` Wireless settings, `android.settings.ZEN_MODE_PRIORITY_SETTINGS` Zen mode priority settings (Android 8+), `android.intent.action.DISMISS_ALARM` Dismiss alarm (Android 6+), `android.intent.action.DISMISS_TIMER` Dismiss timer (Android 9+), `android.intent.action.SET_ALARM` Set alarm, `android.intent.action.SET_TIMER` Set timer (Android 4.4+), `android.intent.action.SHOW_ALARMS` Show alarms (Android 4.4+), `android.intent.action.SHOW_TIMERS` Show timers (Android 8+), `android.intent.action.SNOOZE_ALARM` Snooze alarm (Android 6+), `android.bluetooth.adapter.action.REQUEST_ENABLE` Bluetooth request enable, `android.bluetooth.adapter.action.REQUEST_DISCOVERABLE` Bluetooth request discoverable, `android.intent.action.MEDIA_SEARCH` Media search, `android.media.action.IMAGE_CAPTURE` Image capture, `android.media.action.IMAGE_CAPTURE_SECURE` Image capture secure (Android 4.2+), `android.media.action.MEDIA_PLAY_FROM_SEARCH` Media play from search, `android.media.action.STILL_IMAGE_CAMERA` Still image camera, `android.media.action.STILL_IMAGE_CAMERA_SECURE` Still image camera secure (Android 4.2+), `android.media.action.TEXT_OPEN_FROM_SEARCH` Text open from search (Android 4.2+), `android.media.action.VIDEO_CAMERA` Video camera, `android.media.action.VIDEO_CAPTURE` Video capture, `android.media.action.VIDEO_PLAY_FROM_SEARCH` Video play from search (Android 4.2+), `android.provider.action.REVIEW` Review (Android 10+), `android.provider.action.REVIEW_SECURE` Review secure (Android 10+), `android.provider.MediaStore.RECORD_SOUND` Record sound, `android.os.storage.action.CLEAR_APP_CACHE` Clear app cache (Android 11+), `android.os.storage.action.MANAGE_STORAGE` Manage storage (Android 7.1+), `android.service.wallpaper.CHANGE_LIVE_WALLPAPER` Change live wallpaper (Android 4.1+), `android.service.wallpaper.CROP_AND_SET_WALLPAPER` Crop and set wallpaper (Android 4.4+), `android.service.wallpaper.LIVE_WALLPAPER_CHOOSER` Live wallpaper chooser, `android.net.wifi.PICK_WIFI_NETWORK` Pick Wi-Fi network, `android.net.wifi.action.REQUEST_SCAN_ALWAYS_AVAILABLE` Request scan always available (Android 4.3+) |
| `uri` | Data URI | text, number or '=expr' |
| `mimeType` | MIME type | text, number or '=expr' |
| `categories` | Category | one of: `android.intent.category.ACCESSIBILITY_SHORTCUT_TARGET` Accessibility shortcut target (Android 11+), `android.intent.category.ALTERNATIVE` Alternative, `android.intent.category.APP_BROWSER` App browser (Android 4.0.3+), `android.intent.category.APP_CALCULATOR` App calculator (Android 4.0.3+), `android.intent.category.APP_CALENDAR` App calendar (Android 4.0.3+), `android.intent.category.APP_CONTACTS` App contacts (Android 4.0.3+), `android.intent.category.APP_EMAIL` App e-mail, `android.intent.category.APP_FILES` App files (Android 10+), `android.intent.category.APP_GALLERY` App gallery (Android 4.0.3+), `android.intent.category.APP_MAPS` App maps (Android 4.0.3+), `android.intent.category.APP_MARKET` App market, `android.intent.category.APP_MESSAGING` App messaging (Android 4.0.3+), `android.intent.category.APP_MUSIC` App music (Android 4.0.3+), `android.intent.category.BROWSABLE` Browsable, `android.intent.category.CAR_DOCK` Car dock, `android.intent.category.CAR_MODE` Car mode, `android.intent.category.DEFAULT` Default, `android.intent.category.DESK_DOCK` Desk dock, `android.intent.category.DEVELOPMENT_PREFERENCE` Development preference, `android.intent.category.EMBED` Embed, `android.intent.category.FRAMEWORK_INSTRUMENTATION_TEST` Framework instrumentation test, `android.intent.category.HE_DESK_DOCK` Desk mode (high-end), `android.intent.category.HOME` Home, `android.intent.category.INFO` Info, `android.intent.category.LAUNCHER` Launcher, `android.intent.category.LEANBACK_LAUNCHER` Leanback launcher (Android 5+), `android.intent.category.LE_DESK_DOCK` Desk dock (low-end), `android.intent.category.MONKEY` Monkey, `android.intent.category.OPENABLE` Openable, `android.intent.category.PREFERENCE` Preference, `android.intent.category.SAMPLE_CODE` Sample code, `android.intent.category.SECONDARY_HOME` Secondary home (Android 10+), `android.intent.category.SELECTED_ALTERNATIVE` Selected alternative, `android.intent.category.TAB` Tab, `android.intent.category.TEST` Test, `android.intent.category.TYPED_OPENABLE` Typed open (Android 8+), `android.intent.category.UNIT_TEST` Unit test, `android.intent.category.VOICE` Voice (Android 6+), `android.intent.category.VR_HOME` VR home (Android 8+) |
| `extras` | Extras | text, number or '=expr' |
| `flags` | Flags | one of: `0x1` Grant URI read permission, `0x2` Grant URI write permission, `0x4` From background, `0x10` Exclude stopped packages, `0x40` Grant persistent URI permission (Android 4.4+), `0x80` Grant prefix URI permission (Android 5+), `0x200` Require default (Android 11+), `0x400` Require non-browser (Android 11+), `0x1000` Launch adjacent (Android 7+), `0x2000` Retain in recents (Android 5+), `0x4000` Task on home, `0x8000` Clear task, `0x10000` No animation, `0x20000` Reorder to front, `0x80000` New document (Android 5+), `0x200000` Reset task if needed, `0x800000` Exclude from recents, `0x4000000` Clear top, `0x8000000` Multiple task, `0x10000000` New task, `0x20000000` Single top, `0x40000000` No history |
| `label` | Label | text, number or '=expr' |
| `iconUri` | Icon | text, number or '=expr' |
| `iconStyle` | Style icon | true/false (stored as 1/0) or '=expr' |
| `shortcutId` | Shortcut id (Android 8+) | text, number or '=expr' |

#### Template

```yaml
- id: shortcut_update
  block: ShortcutUpdate
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  packageName:  # Package — app package name text, e.g. com.android.chrome
  className:  # Activity class — text, number or '=expr'
  action:  # Action — android.intent.action.ALL_APPS=All apps, android.intent.action.ANSWER=Answer, android.intent.action.APP_ERROR=App error, android.intent.action.ASSIST=Assist, android.intent.action.ATTACH_DATA=Attach data, android.intent.action.AUTO_REVOKE_PERMISSIONS=Auto revoke permissions (Android 11+), …
  uri:  # Data URI — text, number or '=expr'
  mimeType:  # MIME type — text, number or '=expr'
  categories:  # Category — android.intent.category.ACCESSIBILITY_SHORTCUT_TARGET=Accessibility shortcut target (Android 11+), android.intent.category.ALTERNATIVE=Alternative, android.intent.category.APP_BROWSER=App browser (Android 4.0.3+), android.intent.category.APP_CALCULATOR=App calculator (Android 4.0.3+), android.intent.category.APP_CALENDAR=App calendar (Android 4.0.3+), android.intent.category.APP_CONTACTS=App contacts (Android 4.0.3+), …
  extras:  # Extras — text, number or '=expr'
  flags:  # Flags — 0x1=Grant URI read permission, 0x2=Grant URI write permission, 0x4=From background, 0x10=Exclude stopped packages, 0x40=Grant persistent URI permission (Android 4.4+), 0x80=Grant prefix URI permission (Android 5+), …
  label:  # Label — text, number or '=expr'
  iconUri:  # Icon — text, number or '=expr'
  iconStyle:  # Style icon — true/false (stored as 1/0) or '=expr'
  shortcutId:  # Shortcut id (Android 8+) — text, number or '=expr'
```

## Connectivity

### AirplaneModeEnabled

**Airplane mode enabled?** — Check if airplane mode is enabled.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/airplane_mode_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |

#### Template

```yaml
- id: airplane_mode_enabled
  block: AirplaneModeEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
```

### AirplaneModeSetState

**Airplane mode set state** — Enable or disable airplane mode.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/airplane_mode_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Airplane mode | one of: `1` On, `0` Off; app default `0` |

#### Template

```yaml
- id: airplane_mode_set_state
  block: AirplaneModeSetState
  onComplete: <next block id>  # OK — next block after this action
  state: 0  # Airplane mode — 1=On, 0=Off
```

### BluetoothDeviceBondCreate

**Bluetooth device pair** — Pair with another Bluetooth device.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/bluetooth_device_bond_create.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `deviceAddress` | Device address | text, number or '=expr' |
| `deviceName` | Device name | text, number or '=expr' |

#### Template

```yaml
- id: bluetooth_device_bond_create
  block: BluetoothDeviceBondCreate
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  deviceAddress:  # Device address — text, number or '=expr'
  deviceName:  # Device name — text, number or '=expr'
```

### BluetoothDeviceBondRemove

**Bluetooth device unpair** — Forget a paired Bluetooth device.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/bluetooth_device_bond_remove.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `deviceAddress` | Device address | text, number or '=expr' |
| `deviceName` | Device name | text, number or '=expr' |

#### Template

```yaml
- id: bluetooth_device_bond_remove
  block: BluetoothDeviceBondRemove
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  deviceAddress:  # Device address — text, number or '=expr'
  deviceName:  # Device name — text, number or '=expr'
```

### BluetoothDeviceConnect

**Bluetooth device connect** — Connect to a Bluetooth device.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/bluetooth_device_connect.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When connected; app default `1` |
| `profile` | Device profile | one of: `1` Headset & Hands-free (HSP/HFP), `2` Multimedia audio (A2DP), `4` Input device (HID), `5` Personal area networking (PAN), `11` Multimedia audio sink (A2DP service) (Android 5+), `16` Hands-free client (HFP HF role) (Android 5+), `17` Phone book access client (PBAP PCE role) (Android 7+), `18` Message access client (MAP MCE role) (Android 8+), `19` Human interface device (HID) (Android 9+), `21` Hearing aid (ASHA) (Android 9+), `22` Low energy audio (LEA) (Android 12+) |
| `deviceAddress` | Device address | text, number or '=expr' |
| `deviceName` | Device name | text, number or '=expr' |

#### Template

```yaml
- id: bluetooth_device_connect
  block: BluetoothDeviceConnect
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When connected
  profile:  # Device profile — 1=Headset & Hands-free (HSP/HFP), 2=Multimedia audio (A2DP), 4=Input device (HID), 5=Personal area networking (PAN), 11=Multimedia audio sink (A2DP service) (Android 5+), 16=Hands-free client (HFP HF role) (Android 5+), …
  deviceAddress:  # Device address — text, number or '=expr'
  deviceName:  # Device name — text, number or '=expr'
```

### BluetoothDeviceConnected

**Bluetooth device connected?** — Check if a Bluetooth is connected.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/bluetooth_device_connected.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `deviceAddress` | Device address | text, number or '=expr' |
| `deviceName` | Device name | text, number or '=expr' |
| `deviceClass` | Device type | one of: `0x434` Audiovisual: Camcorder, `0x420` Audiovisual: Car audio, `0x408` Audiovisual: Handsfree, `0x418` Audiovisual: Headphones, `0x428` Audiovisual: HIFI audio, `0x414` Audiovisual: Loudspeaker, `0x410` Audiovisual: Microphone, `0x41c` Audiovisual: Portable audio, `0x424` Audiovisual: Set-top box, `0x400` Audiovisual: Uncategorized, `0x42c` Audiovisual: VCR, `0x430` Audiovisual: Video camera, `0x440` Audiovisual: Video conferencing, `0x43c` Audiovisual: Display & loudspeaker, `0x448` Audiovisual: Gaming toy, `0x438` Audiovisual: Video monitor, `0x404` Audiovisual: Wearable headset, `0x104` Computer: Desktop, `0x110` Computer: Handheld PC/PDA, `0x10c` Computer: Laptop, `0x114` Computer: Palmsized PC/PDA, `0x108` Computer: Server, `0x100` Computer: Uncategorized, `0x118` Computer: Wearable, `0x904` Health: Blood pressure, `0x91c` Health: Data display, `0x910` Health: Glucose, `0x914` Health: Oximeter, `0x918` Health: Pulse rate, `0x908` Health: Thermometer, `0x900` Health: Uncategorized, `0x90c` Health: Weighing, `0x204` Phone: Cellular, `0x208` Phone: Cordless, `0x214` Phone: ISDN, `0x210` Phone: Modem or gateway, `0x20c` Phone: Smart, `0x200` Phone: Uncategorized, `0x810` Toy: Controller, `0x80c` Toy: Doll action figure, `0x814` Toy: Game, `0x804` Toy: Robot, `0x800` Toy: Uncategorized, `0x808` Toy: Vehicle, `0x714` Wearable: Glasses, `0x710` Wearable: Helmet, `0x70c` Wearable: Jacket, `0x708` Wearable: Pager, `0x700` Wearable: Uncategorized, `0x704` Wearable: Wrist watch |
| `pairedOnly` | Paired | true/false (stored as 1/0) or '=expr' |
| `varConnectedDeviceAddress` | Connected device address | variable name (bare word) — output (output) |
| `varConnectedDeviceName` | Connected device name | variable name (bare word) — output (output) |
| `varConnectedDeviceClass` | Connected device type | variable name (bare word) — output (output) |

#### Template

```yaml
- id: bluetooth_device_connected
  block: BluetoothDeviceConnected
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  deviceAddress:  # Device address — text, number or '=expr'
  deviceName:  # Device name — text, number or '=expr'
  deviceClass:  # Device type — 0x434=Audiovisual: Camcorder, 0x420=Audiovisual: Car audio, 0x408=Audiovisual: Handsfree, 0x418=Audiovisual: Headphones, 0x428=Audiovisual: HIFI audio, 0x414=Audiovisual: Loudspeaker, …
  pairedOnly:  # Paired — true/false (stored as 1/0) or '=expr'
  varConnectedDeviceAddress:  # Connected device address — variable name (bare word) — output
  varConnectedDeviceName:  # Connected device name — variable name (bare word) — output
  varConnectedDeviceClass:  # Connected device type — variable name (bare word) — output
```

### BluetoothDeviceDisconnect

**Bluetooth device disconnect** — Disconnect a Bluetooth device.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/bluetooth_device_disconnect.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `profile` | Device profile | one of: `1` Headset & Hands-free (HSP/HFP), `2` Multimedia audio (A2DP), `4` Input device (HID), `5` Personal area networking (PAN), `6` Phone book access (PBAP/PBA), `9` Message access (MAP) (Android 4.4+), `10` SIM access (SAP) (Android 6+), `11` Multimedia audio sink (A2DP service) (Android 5+) |
| `deviceAddress` | Device address | text, number or '=expr' |
| `deviceName` | Device name | text, number or '=expr' |

#### Template

```yaml
- id: bluetooth_device_disconnect
  block: BluetoothDeviceDisconnect
  onComplete: <next block id>  # OK — next block after this action
  profile:  # Device profile — 1=Headset & Hands-free (HSP/HFP), 2=Multimedia audio (A2DP), 4=Input device (HID), 5=Personal area networking (PAN), 6=Phone book access (PBAP/PBA), 9=Message access (MAP) (Android 4.4+), …
  deviceAddress:  # Device address — text, number or '=expr'
  deviceName:  # Device name — text, number or '=expr'
```

### BluetoothDevicePick

**Bluetooth device pick?** — Let user pick a nearby Bluetooth device.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/bluetooth_device_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `deviceClass` | Device type | one of: `0x434` Audiovisual: Camcorder, `0x420` Audiovisual: Car audio, `0x408` Audiovisual: Handsfree, `0x418` Audiovisual: Headphones, `0x428` Audiovisual: HIFI audio, `0x414` Audiovisual: Loudspeaker, `0x410` Audiovisual: Microphone, `0x41c` Audiovisual: Portable audio, `0x424` Audiovisual: Set-top box, `0x400` Audiovisual: Uncategorized, `0x42c` Audiovisual: VCR, `0x430` Audiovisual: Video camera, `0x440` Audiovisual: Video conferencing, `0x43c` Audiovisual: Display & loudspeaker, `0x448` Audiovisual: Gaming toy, `0x438` Audiovisual: Video monitor, `0x404` Audiovisual: Wearable headset, `0x104` Computer: Desktop, `0x110` Computer: Handheld PC/PDA, `0x10c` Computer: Laptop, `0x114` Computer: Palmsized PC/PDA, `0x108` Computer: Server, `0x100` Computer: Uncategorized, `0x118` Computer: Wearable, `0x904` Health: Blood pressure, `0x91c` Health: Data display, `0x910` Health: Glucose, `0x914` Health: Oximeter, `0x918` Health: Pulse rate, `0x908` Health: Thermometer, `0x900` Health: Uncategorized, `0x90c` Health: Weighing, `0x204` Phone: Cellular, `0x208` Phone: Cordless, `0x214` Phone: ISDN, `0x210` Phone: Modem or gateway, `0x20c` Phone: Smart, `0x200` Phone: Uncategorized, `0x810` Toy: Controller, `0x80c` Toy: Doll action figure, `0x814` Toy: Game, `0x804` Toy: Robot, `0x800` Toy: Uncategorized, `0x808` Toy: Vehicle, `0x714` Wearable: Glasses, `0x710` Wearable: Helmet, `0x70c` Wearable: Jacket, `0x708` Wearable: Pager, `0x700` Wearable: Uncategorized, `0x704` Wearable: Wrist watch |
| `pairedOnly` | Paired devices | true/false (stored as 1/0) or '=expr' |
| `varDeviceName` | Picked device name | variable name (bare word) — output (output) |
| `varDeviceAddress` | Picked device address | variable name (bare word) — output (output) |
| `varDeviceClass` | Picked device type | variable name (bare word) — output (output) |

#### Template

```yaml
- id: bluetooth_device_pick
  block: BluetoothDevicePick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  deviceClass:  # Device type — 0x434=Audiovisual: Camcorder, 0x420=Audiovisual: Car audio, 0x408=Audiovisual: Handsfree, 0x418=Audiovisual: Headphones, 0x428=Audiovisual: HIFI audio, 0x414=Audiovisual: Loudspeaker, …
  pairedOnly:  # Paired devices — true/false (stored as 1/0) or '=expr'
  varDeviceName:  # Picked device name — variable name (bare word) — output
  varDeviceAddress:  # Picked device address — variable name (bare word) — output
  varDeviceClass:  # Picked device type — variable name (bare word) — output
```

### BluetoothDeviceScan

**Bluetooth device scan** — Scan for nearby Bluetooth devices.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/bluetooth_device_scan.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `mode` | Scan mode | one of: `0` Active discovery, `1` Passive discovery, `2` Active low energy (Android 4.3+), `3` Passive low energy (Android 6+), `4` Active low latency (Android 6+) |
| `deviceClass` | Device type | one of: `0x434` Audiovisual: Camcorder, `0x420` Audiovisual: Car audio, `0x408` Audiovisual: Handsfree, `0x418` Audiovisual: Headphones, `0x428` Audiovisual: HIFI audio, `0x414` Audiovisual: Loudspeaker, `0x410` Audiovisual: Microphone, `0x41c` Audiovisual: Portable audio, `0x424` Audiovisual: Set-top box, `0x400` Audiovisual: Uncategorized, `0x42c` Audiovisual: VCR, `0x430` Audiovisual: Video camera, `0x440` Audiovisual: Video conferencing, `0x43c` Audiovisual: Display & loudspeaker, `0x448` Audiovisual: Gaming toy, `0x438` Audiovisual: Video monitor, `0x404` Audiovisual: Wearable headset, `0x104` Computer: Desktop, `0x110` Computer: Handheld PC/PDA, `0x10c` Computer: Laptop, `0x114` Computer: Palmsized PC/PDA, `0x108` Computer: Server, `0x100` Computer: Uncategorized, `0x118` Computer: Wearable, `0x904` Health: Blood pressure, `0x91c` Health: Data display, `0x910` Health: Glucose, `0x914` Health: Oximeter, `0x918` Health: Pulse rate, `0x908` Health: Thermometer, `0x900` Health: Uncategorized, `0x90c` Health: Weighing, `0x204` Phone: Cellular, `0x208` Phone: Cordless, `0x214` Phone: ISDN, `0x210` Phone: Modem or gateway, `0x20c` Phone: Smart, `0x200` Phone: Uncategorized, `0x810` Toy: Controller, `0x80c` Toy: Doll action figure, `0x814` Toy: Game, `0x804` Toy: Robot, `0x800` Toy: Uncategorized, `0x808` Toy: Vehicle, `0x714` Wearable: Glasses, `0x710` Wearable: Helmet, `0x70c` Wearable: Jacket, `0x708` Wearable: Pager, `0x700` Wearable: Uncategorized, `0x704` Wearable: Wrist watch |
| `filters` | Filters | text, number or '=expr' |
| `connectableOnly` | Connectable devices (Android 8+) | true/false (stored as 1/0) or '=expr' |
| `pairedOnly` | Paired devices | true/false (stored as 1/0) or '=expr' |
| `varDeviceNames` | Array of device names | variable name (bare word) — output (output) |
| `varDeviceAddresses` | Array of device addresses | variable name (bare word) — output (output) |
| `varDeviceAdvertisements` | Array of device advertisements | variable name (bare word) — output (output) |
| `varDeviceRssis` | Array of signal strengths (dBm) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: bluetooth_device_scan
  block: BluetoothDeviceScan
  onComplete: <next block id>  # OK — next block after this action
  mode:  # Scan mode — 0=Active discovery, 1=Passive discovery, 2=Active low energy (Android 4.3+), 3=Passive low energy (Android 6+), 4=Active low latency (Android 6+)
  deviceClass:  # Device type — 0x434=Audiovisual: Camcorder, 0x420=Audiovisual: Car audio, 0x408=Audiovisual: Handsfree, 0x418=Audiovisual: Headphones, 0x428=Audiovisual: HIFI audio, 0x414=Audiovisual: Loudspeaker, …
  filters:  # Filters — text, number or '=expr'
  connectableOnly:  # Connectable devices (Android 8+) — true/false (stored as 1/0) or '=expr'
  pairedOnly:  # Paired devices — true/false (stored as 1/0) or '=expr'
  varDeviceNames:  # Array of device names — variable name (bare word) — output
  varDeviceAddresses:  # Array of device addresses — variable name (bare word) — output
  varDeviceAdvertisements:  # Array of device advertisements — variable name (bare word) — output
  varDeviceRssis:  # Array of signal strengths (dBm) — variable name (bare word) — output
```

### BluetoothEnabled

**Bluetooth enabled?** — Check if Bluetooth is enabled.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/bluetooth_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |

#### Template

```yaml
- id: bluetooth_enabled
  block: BluetoothEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
```

### BluetoothGattRead

**Bluetooth GATT read** — Read characteristic value from a Bluetooth GATT service.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/bluetooth_gatt_read.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `deviceAddress` | Device address | text, number or '=expr' |
| `deviceName` | Device name | text, number or '=expr' |
| `serviceUuid` | Service UUID | one of: `00001800-0000-1000-8000-00805f9b34fb` Generic Access, `00001801-0000-1000-8000-00805f9b34fb` Generic Attribute, `00001802-0000-1000-8000-00805f9b34fb` Immediate Alert, `00001803-0000-1000-8000-00805f9b34fb` Link Loss, `00001804-0000-1000-8000-00805f9b34fb` Tx Power, `00001805-0000-1000-8000-00805f9b34fb` Current Time, `00001806-0000-1000-8000-00805f9b34fb` Reference Time Update, `00001807-0000-1000-8000-00805f9b34fb` Next DST Change, `00001808-0000-1000-8000-00805f9b34fb` Glucose, `00001809-0000-1000-8000-00805f9b34fb` Health Thermometer, `0000180a-0000-1000-8000-00805f9b34fb` Device Information, `0000180d-0000-1000-8000-00805f9b34fb` Heart Rate, `0000180e-0000-1000-8000-00805f9b34fb` Phone Alert Status, `0000180f-0000-1000-8000-00805f9b34fb` Battery, `00001810-0000-1000-8000-00805f9b34fb` Blood Pressure, `00001811-0000-1000-8000-00805f9b34fb` Alert Notification, `00001812-0000-1000-8000-00805f9b34fb` Human Interface Device, `00001813-0000-1000-8000-00805f9b34fb` Scan Parameters, `00001814-0000-1000-8000-00805f9b34fb` Running Speed and Cadence, `00001815-0000-1000-8000-00805f9b34fb` Automation IO, `00001816-0000-1000-8000-00805f9b34fb` Cycling Speed and Cadence, `00001818-0000-1000-8000-00805f9b34fb` Cycling Power, `00001819-0000-1000-8000-00805f9b34fb` Location and Navigation, `0000181a-0000-1000-8000-00805f9b34fb` Environmental Sensing, `0000181b-0000-1000-8000-00805f9b34fb` Body Composition, `0000181c-0000-1000-8000-00805f9b34fb` User Data, `0000181d-0000-1000-8000-00805f9b34fb` Weight Scale, `0000181e-0000-1000-8000-00805f9b34fb` Bond Management, `0000181f-0000-1000-8000-00805f9b34fb` Continuous Glucose Monitoring, `00001820-0000-1000-8000-00805f9b34fb` Internet Protocol Support, `00001821-0000-1000-8000-00805f9b34fb` Indoor Positioning, `00001822-0000-1000-8000-00805f9b34fb` Pulse Oximeter, `00001823-0000-1000-8000-00805f9b34fb` HTTP Proxy, `00001824-0000-1000-8000-00805f9b34fb` Transport Discovery, `00001825-0000-1000-8000-00805f9b34fb` Object Transfer, `00001826-0000-1000-8000-00805f9b34fb` Fitness Machine, `00001827-0000-1000-8000-00805f9b34fb` Mesh Provisioning, `00001828-0000-1000-8000-00805f9b34fb` Mesh Proxy, `00001829-0000-1000-8000-00805f9b34fb` Reconnection Configuration, `0000183a-0000-1000-8000-00805f9b34fb` Insulin Delivery, `0000183b-0000-1000-8000-00805f9b34fb` Binary Sensor, `0000183c-0000-1000-8000-00805f9b34fb` Emergency Configuration, `0000183d-0000-1000-8000-00805f9b34fb` Authorization Control, `0000183e-0000-1000-8000-00805f9b34fb` Physical Activity Monitor, `00001843-0000-1000-8000-00805f9b34fb` Audio Input Control, `00001844-0000-1000-8000-00805f9b34fb` Volume Control, `00001845-0000-1000-8000-00805f9b34fb` Volume Offset Control, `00001846-0000-1000-8000-00805f9b34fb` Coordinated Set Identification, `00001847-0000-1000-8000-00805f9b34fb` Device Time, `00001848-0000-1000-8000-00805f9b34fb` Media Control, `00001849-0000-1000-8000-00805f9b34fb` Generic Media Control, `0000184a-0000-1000-8000-00805f9b34fb` Constant Tone Extension, `0000184b-0000-1000-8000-00805f9b34fb` Telephone Bearer, `0000184c-0000-1000-8000-00805f9b34fb` Generic Telephone Bearer, `0000184d-0000-1000-8000-00805f9b34fb` Microphone Control, `0000184e-0000-1000-8000-00805f9b34fb` Audio Stream Control, `0000184f-0000-1000-8000-00805f9b34fb` Broadcast Audio Scan, `00001850-0000-1000-8000-00805f9b34fb` Published Audio Capabilities, `00001851-0000-1000-8000-00805f9b34fb` Basic Audio Announcement, `00001852-0000-1000-8000-00805f9b34fb` Broadcast Audio Announcement, `00001853-0000-1000-8000-00805f9b34fb` Common Audio, `00001854-0000-1000-8000-00805f9b34fb` Hearing Aid, `00001855-0000-1000-8000-00805f9b34fb` TMAS, `00001856-0000-1000-8000-00805f9b34fb` Public Broadcast Announcement |
| `serviceInstanceId` | Service instance ID | text, number or '=expr' |
| `characteristicUuid` | Characteristic UUID | one of: `00002a00-0000-1000-8000-00805f9b34fb` Device Name, `00002a01-0000-1000-8000-00805f9b34fb` Appearance, `00002a02-0000-1000-8000-00805f9b34fb` Peripheral Privacy Flag, `00002a03-0000-1000-8000-00805f9b34fb` Reconnection Address, `00002a04-0000-1000-8000-00805f9b34fb` Peripheral Preferred Connection Parameters, `00002a05-0000-1000-8000-00805f9b34fb` Service Changed, `00002a06-0000-1000-8000-00805f9b34fb` Alert Level, `00002a07-0000-1000-8000-00805f9b34fb` Tx Power Level, `00002a08-0000-1000-8000-00805f9b34fb` Date Time, `00002a09-0000-1000-8000-00805f9b34fb` Day of Week, `00002a0a-0000-1000-8000-00805f9b34fb` Day Date Time, `00002a0c-0000-1000-8000-00805f9b34fb` Exact Time 256, `00002a0d-0000-1000-8000-00805f9b34fb` DST Offset, `00002a0e-0000-1000-8000-00805f9b34fb` Time Zone, `00002a0f-0000-1000-8000-00805f9b34fb` Local Time Information, `00002a11-0000-1000-8000-00805f9b34fb` Time with DST, `00002a12-0000-1000-8000-00805f9b34fb` Time Accuracy, `00002a13-0000-1000-8000-00805f9b34fb` Time Source, `00002a14-0000-1000-8000-00805f9b34fb` Reference Time Information, `00002a16-0000-1000-8000-00805f9b34fb` Time Update Control Point, `00002a17-0000-1000-8000-00805f9b34fb` Time Update State, `00002a18-0000-1000-8000-00805f9b34fb` Glucose Measurement, `00002a19-0000-1000-8000-00805f9b34fb` Battery Level, `00002a1c-0000-1000-8000-00805f9b34fb` Temperature Measurement, `00002a1d-0000-1000-8000-00805f9b34fb` Temperature Type, `00002a1e-0000-1000-8000-00805f9b34fb` Intermediate Temperature, `00002a21-0000-1000-8000-00805f9b34fb` Measurement Interval, `00002a22-0000-1000-8000-00805f9b34fb` Boot Keyboard Input Report, `00002a23-0000-1000-8000-00805f9b34fb` System ID, `00002a24-0000-1000-8000-00805f9b34fb` Model Number String, `00002a25-0000-1000-8000-00805f9b34fb` Serial Number String, `00002a26-0000-1000-8000-00805f9b34fb` Firmware Revision String, `00002a27-0000-1000-8000-00805f9b34fb` Hardware Revision String, `00002a28-0000-1000-8000-00805f9b34fb` Software Revision String, `00002a29-0000-1000-8000-00805f9b34fb` Manufacturer Name String, `00002a2a-0000-1000-8000-00805f9b34fb` IEEE 1107320601 Regulatory Certification Data List, `00002a2b-0000-1000-8000-00805f9b34fb` Current Time, `00002a2c-0000-1000-8000-00805f9b34fb` Magnetic Declination, `00002a31-0000-1000-8000-00805f9b34fb` Scan Refresh, `00002a32-0000-1000-8000-00805f9b34fb` Boot Keyboard Output Report, `00002a33-0000-1000-8000-00805f9b34fb` Boot Mouse Input Report, `00002a34-0000-1000-8000-00805f9b34fb` Glucose Measurement Context, `00002a35-0000-1000-8000-00805f9b34fb` Blood Pressure Measurement, `00002a36-0000-1000-8000-00805f9b34fb` Intermediate Cuff Pressure, `00002a37-0000-1000-8000-00805f9b34fb` Heart Rate Measurement, `00002a38-0000-1000-8000-00805f9b34fb` Body Sensor Location, `00002a39-0000-1000-8000-00805f9b34fb` Heart Rate Control Point, `00002a3f-0000-1000-8000-00805f9b34fb` Alert Status, `00002a40-0000-1000-8000-00805f9b34fb` Ringer Control Point, `00002a41-0000-1000-8000-00805f9b34fb` Ringer Setting, `00002a42-0000-1000-8000-00805f9b34fb` Alert Category ID Bit Mask, `00002a43-0000-1000-8000-00805f9b34fb` Alert Category ID, `00002a44-0000-1000-8000-00805f9b34fb` Alert Notification Control Point, `00002a45-0000-1000-8000-00805f9b34fb` Unread Alert Status, `00002a46-0000-1000-8000-00805f9b34fb` New Alert, `00002a47-0000-1000-8000-00805f9b34fb` Supported New Alert Category, `00002a48-0000-1000-8000-00805f9b34fb` Supported Unread Alert Category, `00002a49-0000-1000-8000-00805f9b34fb` Blood Pressure Feature, `00002a4a-0000-1000-8000-00805f9b34fb` HID Information, `00002a4b-0000-1000-8000-00805f9b34fb` Report Map, `00002a4c-0000-1000-8000-00805f9b34fb` HID Control Point, `00002a4d-0000-1000-8000-00805f9b34fb` Report, `00002a4e-0000-1000-8000-00805f9b34fb` Protocol Mode, `00002a4f-0000-1000-8000-00805f9b34fb` Scan Interval Window, `00002a50-0000-1000-8000-00805f9b34fb` PnP ID, `00002a51-0000-1000-8000-00805f9b34fb` Glucose Feature, `00002a52-0000-1000-8000-00805f9b34fb` Record Access Control Point, `00002a53-0000-1000-8000-00805f9b34fb` RSC Measurement, `00002a54-0000-1000-8000-00805f9b34fb` RSC Feature, `00002a55-0000-1000-8000-00805f9b34fb` SC Control Point, `00002a5a-0000-1000-8000-00805f9b34fb` Aggregate, `00002a5b-0000-1000-8000-00805f9b34fb` CSC Measurement, `00002a5c-0000-1000-8000-00805f9b34fb` CSC Feature, `00002a5d-0000-1000-8000-00805f9b34fb` Sensor Location, `00002a5e-0000-1000-8000-00805f9b34fb` PLX SpotCheck Measurement, `00002a5f-0000-1000-8000-00805f9b34fb` PLX Continuous Measurement, `00002a60-0000-1000-8000-00805f9b34fb` PLX Features, `00002a63-0000-1000-8000-00805f9b34fb` Cycling Power Measurement, `00002a64-0000-1000-8000-00805f9b34fb` Cycling Power Vector, `00002a65-0000-1000-8000-00805f9b34fb` Cycling Power Feature, `00002a66-0000-1000-8000-00805f9b34fb` Cycling Power Control Point, `00002a67-0000-1000-8000-00805f9b34fb` Location and Speed, `00002a68-0000-1000-8000-00805f9b34fb` Navigation, `00002a69-0000-1000-8000-00805f9b34fb` Position Quality, `00002a6a-0000-1000-8000-00805f9b34fb` LN Feature, `00002a6b-0000-1000-8000-00805f9b34fb` LN Control Point, `00002a6c-0000-1000-8000-00805f9b34fb` Elevation, `00002a6d-0000-1000-8000-00805f9b34fb` Pressure, `00002a6e-0000-1000-8000-00805f9b34fb` Temperature, `00002a6f-0000-1000-8000-00805f9b34fb` Humidity, `00002a70-0000-1000-8000-00805f9b34fb` True Wind Speed, `00002a71-0000-1000-8000-00805f9b34fb` True Wind Direction, `00002a72-0000-1000-8000-00805f9b34fb` Apparent Wind Speed, `00002a73-0000-1000-8000-00805f9b34fb` Apparent Wind Direction, `00002a74-0000-1000-8000-00805f9b34fb` Gust Factor, `00002a75-0000-1000-8000-00805f9b34fb` Pollen Concentration, `00002a76-0000-1000-8000-00805f9b34fb` UV Index, `00002a77-0000-1000-8000-00805f9b34fb` Irradiance, `00002a78-0000-1000-8000-00805f9b34fb` Rainfall, `00002a79-0000-1000-8000-00805f9b34fb` Wind Chill, `00002a7a-0000-1000-8000-00805f9b34fb` Heat Index, `00002a7b-0000-1000-8000-00805f9b34fb` Dew Point, `00002a7d-0000-1000-8000-00805f9b34fb` Descriptor Value Changed, `00002a7e-0000-1000-8000-00805f9b34fb` Aerobic Heart Rate Lower Limit, `00002a7f-0000-1000-8000-00805f9b34fb` Aerobic Threshold, `00002a80-0000-1000-8000-00805f9b34fb` Age, `00002a81-0000-1000-8000-00805f9b34fb` Anaerobic Heart Rate Lower Limit, `00002a82-0000-1000-8000-00805f9b34fb` Anaerobic Heart Rate Upper Limit, `00002a83-0000-1000-8000-00805f9b34fb` Anaerobic Threshold, `00002a84-0000-1000-8000-00805f9b34fb` Aerobic Heart Rate Upper Limit, `00002a85-0000-1000-8000-00805f9b34fb` Date of Birth, `00002a86-0000-1000-8000-00805f9b34fb` Date of Threshold Assessment, `00002a87-0000-1000-8000-00805f9b34fb` Email Address, `00002a88-0000-1000-8000-00805f9b34fb` Fat Burn Heart Rate Lower Limit, `00002a89-0000-1000-8000-00805f9b34fb` Fat Burn Heart Rate Upper Limit, `00002a8a-0000-1000-8000-00805f9b34fb` First Name, `00002a8b-0000-1000-8000-00805f9b34fb` Five Zone Heart Rate Limits, `00002a8c-0000-1000-8000-00805f9b34fb` Gender, `00002a8d-0000-1000-8000-00805f9b34fb` Heart Rate Max, `00002a8e-0000-1000-8000-00805f9b34fb` Height, `00002a8f-0000-1000-8000-00805f9b34fb` Hip Circumference, `00002a90-0000-1000-8000-00805f9b34fb` Last Name, `00002a91-0000-1000-8000-00805f9b34fb` Maximum Recommended Heart Rate, `00002a92-0000-1000-8000-00805f9b34fb` Resting Heart Rate, `00002a93-0000-1000-8000-00805f9b34fb` Sport Type for Aerobic and Anaerobic Thresholds, `00002a94-0000-1000-8000-00805f9b34fb` Three Zone Heart Rate Limits, `00002a95-0000-1000-8000-00805f9b34fb` Two Zone Heart Rate Limits, `00002a96-0000-1000-8000-00805f9b34fb` VO2 Max, `00002a97-0000-1000-8000-00805f9b34fb` Waist Circumference, `00002a98-0000-1000-8000-00805f9b34fb` Weight, `00002a99-0000-1000-8000-00805f9b34fb` Database Change Increment, `00002a9a-0000-1000-8000-00805f9b34fb` User Index, `00002a9b-0000-1000-8000-00805f9b34fb` Body Composition Feature, `00002a9c-0000-1000-8000-00805f9b34fb` Body Composition Measurement, `00002a9d-0000-1000-8000-00805f9b34fb` Weight Measurement, `00002a9e-0000-1000-8000-00805f9b34fb` Weight Scale Feature, `00002a9f-0000-1000-8000-00805f9b34fb` User Control Point, `00002aa0-0000-1000-8000-00805f9b34fb` Magnetic Flux Density 2D, `00002aa1-0000-1000-8000-00805f9b34fb` Magnetic Flux Density 3D, `00002aa2-0000-1000-8000-00805f9b34fb` Language, `00002aa3-0000-1000-8000-00805f9b34fb` Barometric Pressure Trend, `00002aa4-0000-1000-8000-00805f9b34fb` Bond Management Control Point, `00002aa5-0000-1000-8000-00805f9b34fb` Bond Management Feature, `00002aa6-0000-1000-8000-00805f9b34fb` Central Address Resolution, `00002aa7-0000-1000-8000-00805f9b34fb` CGM Measurement, `00002aa8-0000-1000-8000-00805f9b34fb` CGM Feature, `00002aa9-0000-1000-8000-00805f9b34fb` CGM Status, `00002aaa-0000-1000-8000-00805f9b34fb` CGM Session Start Time, `00002aab-0000-1000-8000-00805f9b34fb` CGM Session Run Time, `00002aac-0000-1000-8000-00805f9b34fb` CGM Specific Ops Control Point, `00002aad-0000-1000-8000-00805f9b34fb` Indoor Positioning Configuration, `00002aae-0000-1000-8000-00805f9b34fb` Latitude, `00002aaf-0000-1000-8000-00805f9b34fb` Longitude, `00002ab0-0000-1000-8000-00805f9b34fb` Local North Coordinate, `00002ab1-0000-1000-8000-00805f9b34fb` Local East Coordinate, `00002ab2-0000-1000-8000-00805f9b34fb` Floor Number, `00002ab3-0000-1000-8000-00805f9b34fb` Altitude, `00002ab4-0000-1000-8000-00805f9b34fb` Uncertainty, `00002ab5-0000-1000-8000-00805f9b34fb` Location Name, `00002ab6-0000-1000-8000-00805f9b34fb` URI, `00002ab7-0000-1000-8000-00805f9b34fb` HTTP Headers, `00002ab8-0000-1000-8000-00805f9b34fb` HTTP Status Code, `00002ab9-0000-1000-8000-00805f9b34fb` HTTP Entity Body, `00002aba-0000-1000-8000-00805f9b34fb` HTTP Control Point, `00002abb-0000-1000-8000-00805f9b34fb` HTTPS Security, `00002abc-0000-1000-8000-00805f9b34fb` TDS Control Point, `00002abd-0000-1000-8000-00805f9b34fb` OTS Feature, `00002abe-0000-1000-8000-00805f9b34fb` Object Name, `00002abf-0000-1000-8000-00805f9b34fb` Object Type, `00002ac0-0000-1000-8000-00805f9b34fb` Object Size, `00002ac1-0000-1000-8000-00805f9b34fb` Object FirstCreated, `00002ac2-0000-1000-8000-00805f9b34fb` Object LastModified, `00002ac3-0000-1000-8000-00805f9b34fb` Object ID, `00002ac4-0000-1000-8000-00805f9b34fb` Object Properties, `00002ac5-0000-1000-8000-00805f9b34fb` Object Action Control Point, `00002ac6-0000-1000-8000-00805f9b34fb` Object List Control Point, `00002ac7-0000-1000-8000-00805f9b34fb` Object List Filter, `00002ac8-0000-1000-8000-00805f9b34fb` Object Changed, `00002ac9-0000-1000-8000-00805f9b34fb` Resolvable Private Address Only, `00002acc-0000-1000-8000-00805f9b34fb` Fitness Machine Feature, `00002acd-0000-1000-8000-00805f9b34fb` Treadmill Data, `00002ace-0000-1000-8000-00805f9b34fb` Cross Trainer Data, `00002acf-0000-1000-8000-00805f9b34fb` Step Climber Data, `00002ad0-0000-1000-8000-00805f9b34fb` Stair Climber Data, `00002ad1-0000-1000-8000-00805f9b34fb` Rower Data, `00002ad2-0000-1000-8000-00805f9b34fb` Indoor Bike Data, `00002ad3-0000-1000-8000-00805f9b34fb` Training Status, `00002ad4-0000-1000-8000-00805f9b34fb` Supported Speed Range, `00002ad5-0000-1000-8000-00805f9b34fb` Supported Inclination Range, `00002ad6-0000-1000-8000-00805f9b34fb` Supported Resistance Level Range, `00002ad7-0000-1000-8000-00805f9b34fb` Supported Heart Rate Range, `00002ad8-0000-1000-8000-00805f9b34fb` Supported Power Range, `00002ad9-0000-1000-8000-00805f9b34fb` Fitness Machine Control Point, `00002ada-0000-1000-8000-00805f9b34fb` Fitness Machine Status, `00002adb-0000-1000-8000-00805f9b34fb` Mesh Provisioning Data In, `00002adc-0000-1000-8000-00805f9b34fb` Mesh Provisioning Data Out, `00002add-0000-1000-8000-00805f9b34fb` Mesh Proxy Data In, `00002ade-0000-1000-8000-00805f9b34fb` Mesh Proxy Data Out, `00002ae0-0000-1000-8000-00805f9b34fb` Average Current, `00002ae1-0000-1000-8000-00805f9b34fb` Average Voltage, `00002ae2-0000-1000-8000-00805f9b34fb` Boolean, `00002ae3-0000-1000-8000-00805f9b34fb` Chromatic Distance from Planckian, `00002ae4-0000-1000-8000-00805f9b34fb` Chromaticity Coordinates, `00002ae5-0000-1000-8000-00805f9b34fb` Chromaticity in CCT and Duv Values, `00002ae6-0000-1000-8000-00805f9b34fb` Chromaticity Tolerance, `00002ae7-0000-1000-8000-00805f9b34fb` CIE 13.31995 Color Rendering Index, `00002ae8-0000-1000-8000-00805f9b34fb` Coefficient, `00002ae9-0000-1000-8000-00805f9b34fb` Correlated Color Temperature, `00002aea-0000-1000-8000-00805f9b34fb` Count 16, `00002aeb-0000-1000-8000-00805f9b34fb` Count 24, `00002aec-0000-1000-8000-00805f9b34fb` Country Code, `00002aed-0000-1000-8000-00805f9b34fb` Date UTC, `00002aee-0000-1000-8000-00805f9b34fb` Electric Current, `00002aef-0000-1000-8000-00805f9b34fb` Electric Current Range, `00002af0-0000-1000-8000-00805f9b34fb` Electric Current Specification, `00002af1-0000-1000-8000-00805f9b34fb` Electric Current Statistics, `00002af2-0000-1000-8000-00805f9b34fb` Energy, `00002af3-0000-1000-8000-00805f9b34fb` Energy in a Period of Day, `00002af4-0000-1000-8000-00805f9b34fb` Event Statistics, `00002af5-0000-1000-8000-00805f9b34fb` Fixed String 16, `00002af6-0000-1000-8000-00805f9b34fb` Fixed String 24, `00002af7-0000-1000-8000-00805f9b34fb` Fixed String 36, `00002af8-0000-1000-8000-00805f9b34fb` Fixed String 8, `00002af9-0000-1000-8000-00805f9b34fb` Generic Level, `00002afa-0000-1000-8000-00805f9b34fb` Global Trade Item Number, `00002afb-0000-1000-8000-00805f9b34fb` Illuminance, `00002afc-0000-1000-8000-00805f9b34fb` Luminous Efficacy, `00002afd-0000-1000-8000-00805f9b34fb` Luminous Energy, `00002afe-0000-1000-8000-00805f9b34fb` Luminous Exposure, `00002aff-0000-1000-8000-00805f9b34fb` Luminous Flux, `00002b00-0000-1000-8000-00805f9b34fb` Luminous Flux Range, `00002b01-0000-1000-8000-00805f9b34fb` Luminous Intensity, `00002b02-0000-1000-8000-00805f9b34fb` Mass Flow, `00002b03-0000-1000-8000-00805f9b34fb` Perceived Lightness, `00002b04-0000-1000-8000-00805f9b34fb` Percentage 8, `00002b05-0000-1000-8000-00805f9b34fb` Power, `00002b06-0000-1000-8000-00805f9b34fb` Power Specification, `00002b07-0000-1000-8000-00805f9b34fb` Relative Runtime in a Current Range, `00002b08-0000-1000-8000-00805f9b34fb` Relative Runtime in a Generic Level Range, `00002b09-0000-1000-8000-00805f9b34fb` Relative Value in a Voltage Range, `00002b0a-0000-1000-8000-00805f9b34fb` Relative Value in an Illuminance Range, `00002b0b-0000-1000-8000-00805f9b34fb` Relative Value in a Period of Day, `00002b0c-0000-1000-8000-00805f9b34fb` Relative Value in a Temperature Range, `00002b0d-0000-1000-8000-00805f9b34fb` Temperature 8, `00002b0e-0000-1000-8000-00805f9b34fb` Temperature 8 in a Period of Day, `00002b0f-0000-1000-8000-00805f9b34fb` Temperature 8 Statistics, `00002b10-0000-1000-8000-00805f9b34fb` Temperature Range, `00002b11-0000-1000-8000-00805f9b34fb` Temperature Statistics, `00002b12-0000-1000-8000-00805f9b34fb` Time Decihour 8, `00002b13-0000-1000-8000-00805f9b34fb` Time Exponential 8, `00002b14-0000-1000-8000-00805f9b34fb` Time Hour 24, `00002b15-0000-1000-8000-00805f9b34fb` Time Millisecond 24, `00002b16-0000-1000-8000-00805f9b34fb` Time Second 16, `00002b17-0000-1000-8000-00805f9b34fb` Time Second 8, `00002b18-0000-1000-8000-00805f9b34fb` Voltage, `00002b19-0000-1000-8000-00805f9b34fb` Voltage Specification, `00002b1a-0000-1000-8000-00805f9b34fb` Voltage Statistics, `00002b1b-0000-1000-8000-00805f9b34fb` Volume Flow, `00002b1c-0000-1000-8000-00805f9b34fb` Chromaticity Coordinate, `00002b1d-0000-1000-8000-00805f9b34fb` RC Feature, `00002b1e-0000-1000-8000-00805f9b34fb` RC Settings, `00002b1f-0000-1000-8000-00805f9b34fb` Reconnection Configuration Control Point, `00002b20-0000-1000-8000-00805f9b34fb` IDD Status Changed, `00002b21-0000-1000-8000-00805f9b34fb` IDD Status, `00002b22-0000-1000-8000-00805f9b34fb` IDD Annunciation Status, `00002b23-0000-1000-8000-00805f9b34fb` IDD Features, `00002b24-0000-1000-8000-00805f9b34fb` IDD Status Reader Control Point, `00002b25-0000-1000-8000-00805f9b34fb` IDD Command Control Point, `00002b26-0000-1000-8000-00805f9b34fb` IDD Command Data, `00002b27-0000-1000-8000-00805f9b34fb` IDD Record Access Control Point, `00002b28-0000-1000-8000-00805f9b34fb` IDD History Data, `00002b29-0000-1000-8000-00805f9b34fb` Client Supported Features, `00002b2a-0000-1000-8000-00805f9b34fb` Database Hash, `00002b2b-0000-1000-8000-00805f9b34fb` BSS Control Point, `00002b2c-0000-1000-8000-00805f9b34fb` BSS Response, `00002b2d-0000-1000-8000-00805f9b34fb` Emergency ID, `00002b2e-0000-1000-8000-00805f9b34fb` Emergency Text, `00002b2f-0000-1000-8000-00805f9b34fb` ACS Status, `00002b30-0000-1000-8000-00805f9b34fb` ACS Data In, `00002b31-0000-1000-8000-00805f9b34fb` ACS Data Out Notify, `00002b32-0000-1000-8000-00805f9b34fb` ACS Data Out Indicate, `00002b33-0000-1000-8000-00805f9b34fb` ACS Control Point, `00002b34-0000-1000-8000-00805f9b34fb` Enhanced Blood Pressure Measurement, `00002b35-0000-1000-8000-00805f9b34fb` Enhanced Intermediate Cuff Pressure, `00002b36-0000-1000-8000-00805f9b34fb` Blood Pressure Record, `00002b37-0000-1000-8000-00805f9b34fb` Registered User, `00002b38-0000-1000-8000-00805f9b34fb` BREDR Handover Data, `00002b39-0000-1000-8000-00805f9b34fb` Bluetooth SIG Data, `00002b3a-0000-1000-8000-00805f9b34fb` Server Supported Features, `00002b3b-0000-1000-8000-00805f9b34fb` Physical Activity Monitor Features, `00002b3c-0000-1000-8000-00805f9b34fb` General Activity Instantaneous Data, `00002b3d-0000-1000-8000-00805f9b34fb` General Activity Summary Data, `00002b3e-0000-1000-8000-00805f9b34fb` CardioRespiratory Activity Instantaneous Data, `00002b3f-0000-1000-8000-00805f9b34fb` CardioRespiratory Activity Summary Data, `00002b40-0000-1000-8000-00805f9b34fb` Step Counter Activity Summary Data, `00002b41-0000-1000-8000-00805f9b34fb` Sleep Activity Instantaneous Data, `00002b42-0000-1000-8000-00805f9b34fb` Sleep Activity Summary Data, `00002b43-0000-1000-8000-00805f9b34fb` Physical Activity Monitor Control Point, `00002b44-0000-1000-8000-00805f9b34fb` Activity Current Session, `00002b45-0000-1000-8000-00805f9b34fb` Physical Activity Session Descriptor, `00002b46-0000-1000-8000-00805f9b34fb` Preferred Units, `00002b47-0000-1000-8000-00805f9b34fb` High Resolution Height, `00002b48-0000-1000-8000-00805f9b34fb` Middle Name, `00002b49-0000-1000-8000-00805f9b34fb` Stride Length, `00002b4a-0000-1000-8000-00805f9b34fb` Handedness, `00002b4b-0000-1000-8000-00805f9b34fb` Device Wearing Position, `00002b4c-0000-1000-8000-00805f9b34fb` Four Zone Heart Rate Limits, `00002b4d-0000-1000-8000-00805f9b34fb` High Intensity Exercise Threshold, `00002b4e-0000-1000-8000-00805f9b34fb` Activity Goal, `00002b4f-0000-1000-8000-00805f9b34fb` Sedentary Interval Notification, `00002b50-0000-1000-8000-00805f9b34fb` Caloric Intake, `00002b51-0000-1000-8000-00805f9b34fb` TMAP Role, `00002b77-0000-1000-8000-00805f9b34fb` Audio Input State, `00002b78-0000-1000-8000-00805f9b34fb` Gain Settings Attribute, `00002b79-0000-1000-8000-00805f9b34fb` Audio Input Type, `00002b7a-0000-1000-8000-00805f9b34fb` Audio Input Status, `00002b7b-0000-1000-8000-00805f9b34fb` Audio Input Control Point, `00002b7c-0000-1000-8000-00805f9b34fb` Audio Input Description, `00002b7d-0000-1000-8000-00805f9b34fb` Volume State, `00002b7e-0000-1000-8000-00805f9b34fb` Volume Control Point, `00002b7f-0000-1000-8000-00805f9b34fb` Volume Flags, `00002b80-0000-1000-8000-00805f9b34fb` Volume Offset State, `00002b81-0000-1000-8000-00805f9b34fb` Audio Location, `00002b82-0000-1000-8000-00805f9b34fb` Volume Offset Control Point, `00002b83-0000-1000-8000-00805f9b34fb` Audio Output Description, `00002b84-0000-1000-8000-00805f9b34fb` Set Identity Resolving Key, `00002b85-0000-1000-8000-00805f9b34fb` Coordinated Set Size, `00002b86-0000-1000-8000-00805f9b34fb` Set Member Lock, `00002b87-0000-1000-8000-00805f9b34fb` Set Member Rank, `00002b89-0000-1000-8000-00805f9b34fb` Apparent Energy 32, `00002b8a-0000-1000-8000-00805f9b34fb` Apparent Power, `00002b8c-0000-1000-8000-00805f9b34fb` CO2 Concentration, `00002b8d-0000-1000-8000-00805f9b34fb` Cosine of the Angle, `00002b8e-0000-1000-8000-00805f9b34fb` Device Time Feature, `00002b8f-0000-1000-8000-00805f9b34fb` Device Time Parameters, `00002b90-0000-1000-8000-00805f9b34fb` Device Time, `00002b91-0000-1000-8000-00805f9b34fb` Device Time Control Point, `00002b92-0000-1000-8000-00805f9b34fb` Time Change Log Data, `00002b93-0000-1000-8000-00805f9b34fb` Media Player Name, `00002b94-0000-1000-8000-00805f9b34fb` Media Player Icon Object ID, `00002b95-0000-1000-8000-00805f9b34fb` Media Player Icon URL, `00002b96-0000-1000-8000-00805f9b34fb` Track Changed, `00002b97-0000-1000-8000-00805f9b34fb` Track Title, `00002b98-0000-1000-8000-00805f9b34fb` Track Duration, `00002b99-0000-1000-8000-00805f9b34fb` Track Position, `00002b9a-0000-1000-8000-00805f9b34fb` Playback Speed, `00002b9b-0000-1000-8000-00805f9b34fb` Seeking Speed, `00002b9c-0000-1000-8000-00805f9b34fb` Current Track Segments Object ID, `00002b9d-0000-1000-8000-00805f9b34fb` Current Track Object ID, `00002b9e-0000-1000-8000-00805f9b34fb` Next Track Object ID, `00002b9f-0000-1000-8000-00805f9b34fb` Parent Group Object ID, `00002ba0-0000-1000-8000-00805f9b34fb` Current Group Object ID, `00002ba1-0000-1000-8000-00805f9b34fb` Playing Order, `00002ba2-0000-1000-8000-00805f9b34fb` Playing Orders Supported, `00002ba3-0000-1000-8000-00805f9b34fb` Media State, `00002ba4-0000-1000-8000-00805f9b34fb` Media Control Point, `00002ba5-0000-1000-8000-00805f9b34fb` Media Control Point Opcodes Supported, `00002ba6-0000-1000-8000-00805f9b34fb` Search Results Object ID, `00002ba7-0000-1000-8000-00805f9b34fb` Search Control Point, `00002ba8-0000-1000-8000-00805f9b34fb` Energy 32, `00002ba9-0000-1000-8000-00805f9b34fb` Media Player Icon Object Type, `00002baa-0000-1000-8000-00805f9b34fb` Track Segments Object Type, `00002bab-0000-1000-8000-00805f9b34fb` Track Object Type, `00002bac-0000-1000-8000-00805f9b34fb` Group Object Type, `00002bad-0000-1000-8000-00805f9b34fb` Constant Tone Extension Enable, `00002bae-0000-1000-8000-00805f9b34fb` Advertising Constant Tone Extension Minimum Length, `00002baf-0000-1000-8000-00805f9b34fb` Advertising Constant Tone Extension Minimum Transmit Count, `00002bb0-0000-1000-8000-00805f9b34fb` Advertising Constant Tone Extension Transmit Duration, `00002bb1-0000-1000-8000-00805f9b34fb` Advertising Constant Tone Extension Interval, `00002bb2-0000-1000-8000-00805f9b34fb` Advertising Constant Tone Extension PHY, `00002bb3-0000-1000-8000-00805f9b34fb` Bearer Provider Name, `00002bb4-0000-1000-8000-00805f9b34fb` Bearer UCI, `00002bb5-0000-1000-8000-00805f9b34fb` Bearer Technology, `00002bb6-0000-1000-8000-00805f9b34fb` Bearer URI Schemes Supported List, `00002bb7-0000-1000-8000-00805f9b34fb` Bearer Signal Strength, `00002bb8-0000-1000-8000-00805f9b34fb` Bearer Signal Strength Reporting Interval, `00002bb9-0000-1000-8000-00805f9b34fb` Bearer List Current Calls, `00002bba-0000-1000-8000-00805f9b34fb` Content Control ID, `00002bbb-0000-1000-8000-00805f9b34fb` Status Flags, `00002bbc-0000-1000-8000-00805f9b34fb` Incoming Call Target Bearer URI, `00002bbd-0000-1000-8000-00805f9b34fb` Call State, `00002bbe-0000-1000-8000-00805f9b34fb` Call Control Point, `00002bbf-0000-1000-8000-00805f9b34fb` Call Control Point Optional Opcodes, `00002bc0-0000-1000-8000-00805f9b34fb` Termination Reason, `00002bc1-0000-1000-8000-00805f9b34fb` Incoming Call, `00002bc2-0000-1000-8000-00805f9b34fb` Call Friendly Name, `00002bc3-0000-1000-8000-00805f9b34fb` Mute, `00002bc4-0000-1000-8000-00805f9b34fb` Sink ASE, `00002bc5-0000-1000-8000-00805f9b34fb` Source ASE, `00002bc6-0000-1000-8000-00805f9b34fb` ASE Control Point, `00002bc7-0000-1000-8000-00805f9b34fb` Broadcast Audio Scan Control Point, `00002bc8-0000-1000-8000-00805f9b34fb` Broadcast Receive State, `00002bc9-0000-1000-8000-00805f9b34fb` Sink PAC, `00002bca-0000-1000-8000-00805f9b34fb` Sink Audio Locations, `00002bcb-0000-1000-8000-00805f9b34fb` Source PAC, `00002bcc-0000-1000-8000-00805f9b34fb` Source Audio Locations, `00002bcd-0000-1000-8000-00805f9b34fb` Available Audio Contexts, `00002bce-0000-1000-8000-00805f9b34fb` Supported Audio Contexts, `00002bcf-0000-1000-8000-00805f9b34fb` Ammonia Concentration, `00002bd0-0000-1000-8000-00805f9b34fb` Carbon Monoxide Concentration, `00002bd1-0000-1000-8000-00805f9b34fb` Methane Concentration, `00002bd2-0000-1000-8000-00805f9b34fb` Nitrogen Dioxide Concentration, `00002bd3-0000-1000-8000-00805f9b34fb` NonMethane Volatile Organic Compounds Concentration, `00002bd4-0000-1000-8000-00805f9b34fb` Ozone Concentration, `00002bd5-0000-1000-8000-00805f9b34fb` Particulate Matter PM1 Concentration, `00002bd6-0000-1000-8000-00805f9b34fb` Particulate Matter PM2.5 Concentration, `00002bd7-0000-1000-8000-00805f9b34fb` Particulate Matter PM10 Concentration, `00002bd8-0000-1000-8000-00805f9b34fb` Sulfur Dioxide Concentration, `00002bd9-0000-1000-8000-00805f9b34fb` Sulfur Hexafluoride Concentration, `00002bda-0000-1000-8000-00805f9b34fb` Hearing Aid Features, `00002bdb-0000-1000-8000-00805f9b34fb` Hearing Aid Preset Control Point, `00002bdc-0000-1000-8000-00805f9b34fb` Active Preset Index, `00002bde-0000-1000-8000-00805f9b34fb` Fixed String 64, `00002bdf-0000-1000-8000-00805f9b34fb` High Temperature, `00002be0-0000-1000-8000-00805f9b34fb` High Voltage, `00002be1-0000-1000-8000-00805f9b34fb` Light Distribution, `00002be2-0000-1000-8000-00805f9b34fb` Light Output, `00002be3-0000-1000-8000-00805f9b34fb` Light Source Type, `00002be4-0000-1000-8000-00805f9b34fb` Noise, `00002be5-0000-1000-8000-00805f9b34fb` Relative Runtime in a Correlated Color Temperature Range, `00002be6-0000-1000-8000-00805f9b34fb` Time Second 32, `00002be7-0000-1000-8000-00805f9b34fb` VOC Concentration, `00002be8-0000-1000-8000-00805f9b34fb` Voltage Frequency, `00002be9-0000-1000-8000-00805f9b34fb` Battery Critical Status, `00002bea-0000-1000-8000-00805f9b34fb` Battery Health Status, `00002beb-0000-1000-8000-00805f9b34fb` Battery Health Information, `00002bec-0000-1000-8000-00805f9b34fb` Battery Information, `00002bed-0000-1000-8000-00805f9b34fb` Battery Level Status, `00002bee-0000-1000-8000-00805f9b34fb` Battery Time Status, `00002bef-0000-1000-8000-00805f9b34fb` Estimated Service Date, `00002bf0-0000-1000-8000-00805f9b34fb` Battery Energy Status |
| `characteristicInstanceId` | Characteristic instance ID | text, number or '=expr' |
| `valueFormat` | Value format | one of: `0x1` boolean, `0x2` uint2, `0x3` uint4, `0x4` uint8, `0x5` uint12, `0x6` uint16, `0x7` uint24, `0x8` uint32, `0x9` uint48, `0xa` uint64, `0xc` sint8, `0xd` sint12, `0xe` sint16, `0xf` sint24, `0x10` sint32, `0x11` sint48, `0x12` sint64, `0x14` float32, `0x15` float64, `0x16` medfloat16, `0x17` medfloat32, `0x18` uint16[2], `0x19` utf8s, `0x1a` utf16s |
| `valueOffset` | Value offset | text, number or '=expr' |
| `varResult` | Characteristic value | variable name (bare word) — output (output) |

#### Template

```yaml
- id: bluetooth_gatt_read
  block: BluetoothGattRead
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  deviceAddress:  # Device address — text, number or '=expr'
  deviceName:  # Device name — text, number or '=expr'
  serviceUuid:  # Service UUID — 00001800-0000-1000-8000-00805f9b34fb=Generic Access, 00001801-0000-1000-8000-00805f9b34fb=Generic Attribute, 00001802-0000-1000-8000-00805f9b34fb=Immediate Alert, 00001803-0000-1000-8000-00805f9b34fb=Link Loss, 00001804-0000-1000-8000-00805f9b34fb=Tx Power, 00001805-0000-1000-8000-00805f9b34fb=Current Time, …
  serviceInstanceId:  # Service instance ID — text, number or '=expr'
  characteristicUuid:  # Characteristic UUID — 00002a00-0000-1000-8000-00805f9b34fb=Device Name, 00002a01-0000-1000-8000-00805f9b34fb=Appearance, 00002a02-0000-1000-8000-00805f9b34fb=Peripheral Privacy Flag, 00002a03-0000-1000-8000-00805f9b34fb=Reconnection Address, 00002a04-0000-1000-8000-00805f9b34fb=Peripheral Preferred Connection Parameters, 00002a05-0000-1000-8000-00805f9b34fb=Service Changed, …
  characteristicInstanceId:  # Characteristic instance ID — text, number or '=expr'
  valueFormat:  # Value format — 0x1=boolean, 0x2=uint2, 0x3=uint4, 0x4=uint8, 0x5=uint12, 0x6=uint16, …
  valueOffset:  # Value offset — text, number or '=expr'
  varResult:  # Characteristic value — variable name (bare word) — output
```

### BluetoothSetState

**Bluetooth set state** — Enable or disable Bluetooth.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/bluetooth_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Bluetooth | one of: `1` On, `0` Off |

#### Template

```yaml
- id: bluetooth_set_state
  block: BluetoothSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # Bluetooth — 1=On, 0=Off
```

### BluetoothTetherEnabled

**Bluetooth tethering enabled?** — Check if Bluetooth tethering is enabled.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/bluetooth_tether_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |

#### Template

```yaml
- id: bluetooth_tether_enabled
  block: BluetoothTetherEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
```

### BluetoothTetherSetState

**Bluetooth tethering set state** — Enable or disable Bluetooth tethering.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/bluetooth_tether_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Bluetooth tethering | one of: `1` On, `0` Off |

#### Template

```yaml
- id: bluetooth_tether_set_state
  block: BluetoothTetherSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # Bluetooth tethering — 1=On, 0=Off
```

### DataNetworkDefault

**Data network default?** — Check default data network capabilities.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/data_network_default.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `capabilities` | Network capabilities | one of: `0` MMS, `1` SUPL, `2` DUN, `3` FOTA, `4` IMS, `5` CBS, `6` Wi-Fi P2P, `7` IA, `8` RCS (Android 5+), `9` XCAP (Android 5+), `10` EIMS, `11` Not metered, `12` Internet (Android 5+), `13` Not restricted (Android 5+), `14` Trusted (Android 5+), `15` Not VPN (Android 5+), `16` Validated (Android 6+), `17` Captive portal (Android 6+), `18` Not roaming (Android 9+), `19` Foreground (Android 9+), `20` Not congested (Android 9+), `21` Not suspended (Android 9+), `22` OEM paid (Android 9+), `23` MCX (Android 10+), `24` Partial connectivity (Android 10+), `25` Temporarily not unmetered (Android 11+), `26` OEM private (Android 12+), `27` Vehicle internal (Android 12+), `28` Not VCN managed (Android 12+), `29` Enterprise (Android 12+), `30` VSIM (Android 12+), `31` BIP (Android 12+), `32` Head unit (Android 12+), `33` MMTel (Android 13+), `34` Prioritize latency (Android 13+), `35` Prioritize bandwidth (Android 13+) |
| `transports` | Network interface | one of: `0` Mobile, `1` Wi-Fi, `2` Bluetooth, `3` Ethernet (Android 5+), `4` VPN (Android 5+), `5` Wi-Fi Aware (Android 8+), `6` LoWPAN (Android 8.1+), `8` USB (Android 12+), `9` Thread (Android 14+), `10` Satellite (Android 15+) |
| `varIpAddresses` | Array of IP addresses | variable name (bare word) — output (output) |
| `varInterfaceName` | Network interface name | variable name (bare word) — output (output) |
| `varDownloadBandwidth` | Download link speed (bit/s) | variable name (bare word) — output (output) |
| `varUploadBandwidth` | Upload link speed (bit/s) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: data_network_default
  block: DataNetworkDefault
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  capabilities:  # Network capabilities — 0=MMS, 1=SUPL, 2=DUN, 3=FOTA, 4=IMS, 5=CBS, …
  transports:  # Network interface — 0=Mobile, 1=Wi-Fi, 2=Bluetooth, 3=Ethernet (Android 5+), 4=VPN (Android 5+), 5=Wi-Fi Aware (Android 8+), …
  varIpAddresses:  # Array of IP addresses — variable name (bare word) — output
  varInterfaceName:  # Network interface name — variable name (bare word) — output
  varDownloadBandwidth:  # Download link speed (bit/s) — variable name (bare word) — output
  varUploadBandwidth:  # Upload link speed (bit/s) — variable name (bare word) — output
```

### DataUsage

**Data usage** — Get network data usage statistics.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/data_usage.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `networkInterface` | Network interface | one of: `5` Ethernet (Android 11-), `6` Mobile, `7` Wi-Fi |
| `minTimestamp` | Minimum timestamp | time in seconds since epoch ('=Now', '=date(...)')  |
| `maxTimestamp` | Maximum timestamp | time in seconds since epoch ('=Now', '=date(...)')  |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `subscriptionId` | Subscription id (Android 9-) | text, number or '=expr' |
| `ssid` | Network name (SSID) (Android 11-) | text, number or '=expr' |
| `varTransferred` | Bytes transferred | variable name (bare word) — output (output) |
| `varDownloaded` | Bytes downloaded | variable name (bare word) — output (output) |
| `varUploaded` | Bytes uploaded | variable name (bare word) — output (output) |

#### Template

```yaml
- id: data_usage
  block: DataUsage
  onComplete: <next block id>  # OK — next block after this action
  networkInterface:  # Network interface — 5=Ethernet (Android 11-), 6=Mobile, 7=Wi-Fi
  minTimestamp:  # Minimum timestamp — time in seconds since epoch ('=Now', '=date(...)') 
  maxTimestamp:  # Maximum timestamp — time in seconds since epoch ('=Now', '=date(...)') 
  packageName:  # Package — app package name text, e.g. com.android.chrome
  subscriptionId:  # Subscription id (Android 9-) — text, number or '=expr'
  ssid:  # Network name (SSID) (Android 11-) — text, number or '=expr'
  varTransferred:  # Bytes transferred — variable name (bare word) — output
  varDownloaded:  # Bytes downloaded — variable name (bare word) — output
  varUploaded:  # Bytes uploaded — variable name (bare word) — output
```

### EthernetTetherSetState

**Ethernet tether set state** — Enable or disable Ethernet tethering.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/ethernet_tether_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Ethernet tethering | one of: `1` On, `0` Off |

#### Template

```yaml
- id: ethernet_tether_set_state
  block: EthernetTetherSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # Ethernet tethering — 1=On, 0=Off
```

### HttpAcceptTcp

**HTTP accept** — Listen for incoming HTTP requests.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/http_accept_tcp.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `alias` | Keychain alias | text, number or '=expr' |
| `method` | Request method | one of: `DELETE` DELETE, `GET` GET, `HEAD` HEAD, `OPTIONS` OPTIONS, `PATCH` PATCH, `POST` POST, `PUT` PUT, `TRACE` TRACE |
| `uri` | Request URI | text, number or '=expr' |
| `contentType` | Request content type | one of: `*/*` Any, `audio/*` Audio, `image/*` Image, `text/*` Text, `video/*` Video, `application/json` JSON, `application/x-www-form-urlencoded` WWW form, `application/xml` XML, `multipart/form-data` Form-data |
| `saveBody` | Save request | one of: `0` Don’t save, `1` Save to variable as text, `2` Save to file |
| `bodyPath` | Request content path | file path text or '=expr' |
| `varRequestUri` | Request URI | variable name (bare word) — output (output) |
| `varRequestBody` | Request content body | variable name (bare word) — output (output) |
| `varRequestHeaders` | Request headers | variable name (bare word) — output (output) |
| `networkInterface` | Network interface | one of: `0` Mobile, `1` Wi-Fi, `2` Bluetooth, `3` Ethernet, `4` VPN (Android 5+), `5` Wi-Fi Aware (Android 8+), `6` LoWPAN (Android 8.1+), `8` USB (Android 12+), `9` Thread (Android 14+), `10` Satellite (Android 15+), `0x40000001` Loopback |
| `port` | Port | text, number or '=expr' |

#### Template

```yaml
- id: http_accept_tcp
  block: HttpAcceptTcp
  onComplete: <next block id>  # OK — next block after this action
  alias:  # Keychain alias — text, number or '=expr'
  method:  # Request method — DELETE=DELETE, GET=GET, HEAD=HEAD, OPTIONS=OPTIONS, PATCH=PATCH, POST=POST, …
  uri:  # Request URI — text, number or '=expr'
  contentType:  # Request content type — */*=Any, audio/*=Audio, image/*=Image, text/*=Text, video/*=Video, application/json=JSON, …
  saveBody:  # Save request — 0=Don’t save, 1=Save to variable as text, 2=Save to file
  bodyPath:  # Request content path — file path text or '=expr'
  varRequestUri:  # Request URI — variable name (bare word) — output
  varRequestBody:  # Request content body — variable name (bare word) — output
  varRequestHeaders:  # Request headers — variable name (bare word) — output
  networkInterface:  # Network interface — 0=Mobile, 1=Wi-Fi, 2=Bluetooth, 3=Ethernet, 4=VPN (Android 5+), 5=Wi-Fi Aware (Android 8+), …
  port:  # Port — text, number or '=expr'
```

### HttpRequest

**HTTP request** — Download content from the internet.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/http_request.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `networkInterface` | Network interface (Android 5+) | one of: `0` Mobile, `1` Wi-Fi, `2` Bluetooth, `3` Ethernet (Android 5+), `4` VPN (Android 5+), `5` Wi-Fi Aware (Android 8+), `6` LoWPAN (Android 8.1+), `8` USB (Android 12+), `9` Thread (Android 14+), `10` Satellite (Android 15+) |
| `url` | Request URL | text, number or '=expr' |
| `method` | Request method | one of: `DELETE` DELETE, `GET` GET, `HEAD` HEAD, `OPTIONS` OPTIONS, `PATCH` PATCH, `POST` POST, `PUT` PUT, `TRACE` TRACE |
| `account` | Basic authorization account | text, number or '=expr' |
| `timeout` | Timeout | number of seconds or '=expr' |
| `alias` | Keychain alias | text, number or '=expr' |
| `trust` | Certificate | true/false (stored as 1/0) or '=expr' |
| `dontRedirect` | Redirect | true/false (stored as 1/0) or '=expr' |
| `contentType` | Request content type | one of: `application/json` JSON, `application/x-www-form-urlencoded` WWW form, `application/xml` XML, `text/plain` Text |
| `bodyPart` | Request content body | text, number or '=expr' |
| `bodyPath` | Request content path | file path text or '=expr' |
| `headers` | Request headers | text, number or '=expr' |
| `saveResponse` | Save response | one of: `0` Don’t save, `1` Save to variable as text, `2` Save to file |
| `responsePath` | Response path | file path text or '=expr' |
| `varResponseCode` | Response status code | variable name (bare word) — output (output) |
| `varResponseBody` | Response content or filename | variable name (bare word) — output (output) |
| `varResponseHeaders` | Response headers dictionary | variable name (bare word) — output (output) |

#### Template

```yaml
- id: http_request
  block: HttpRequest
  onComplete: <next block id>  # OK — next block after this action
  networkInterface:  # Network interface (Android 5+) — 0=Mobile, 1=Wi-Fi, 2=Bluetooth, 3=Ethernet (Android 5+), 4=VPN (Android 5+), 5=Wi-Fi Aware (Android 8+), …
  url:  # Request URL — text, number or '=expr'
  method:  # Request method — DELETE=DELETE, GET=GET, HEAD=HEAD, OPTIONS=OPTIONS, PATCH=PATCH, POST=POST, …
  account:  # Basic authorization account — text, number or '=expr'
  timeout:  # Timeout — number of seconds or '=expr'
  alias:  # Keychain alias — text, number or '=expr'
  trust:  # Certificate — true/false (stored as 1/0) or '=expr'
  dontRedirect:  # Redirect — true/false (stored as 1/0) or '=expr'
  contentType:  # Request content type — application/json=JSON, application/x-www-form-urlencoded=WWW form, application/xml=XML, text/plain=Text
  bodyPart:  # Request content body — text, number or '=expr'
  bodyPath:  # Request content path — file path text or '=expr'
  headers:  # Request headers — text, number or '=expr'
  saveResponse:  # Save response — 0=Don’t save, 1=Save to variable as text, 2=Save to file
  responsePath:  # Response path — file path text or '=expr'
  varResponseCode:  # Response status code — variable name (bare word) — output
  varResponseBody:  # Response content or filename — variable name (bare word) — output
  varResponseHeaders:  # Response headers dictionary — variable name (bare word) — output
```

### HttpResponse

**HTTP response** — Send a response to incoming HTTP request.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/http_response.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `statusCode` | Response status code | one of: `200` OK, `201` Created, `202` Accepted, `204` No Content, `301` Moved Permanently, `302` Found (previously Moved temporarily), `304` Not Modified, `400` Bad Request, `401` Unauthorized, `403` Forbidden, `404` Not found, `410` Gone, `500` Internal Server Error, `503` Service Unavailable |
| `contentType` | Response content type | one of: `application/json` JSON, `application/xml` XML, `text/plain` Text, `text/html` HTML |
| `bodyPart` | Response content body | text, number or '=expr' |
| `bodyPath` | Response content path | file path text or '=expr' |
| `headers` | Response headers | text, number or '=expr' |

#### Template

```yaml
- id: http_response
  block: HttpResponse
  onComplete: <next block id>  # OK — next block after this action
  statusCode:  # Response status code — 200=OK, 201=Created, 202=Accepted, 204=No Content, 301=Moved Permanently, 302=Found (previously Moved temporarily), …
  contentType:  # Response content type — application/json=JSON, application/xml=XML, text/plain=Text, text/html=HTML
  bodyPart:  # Response content body — text, number or '=expr'
  bodyPath:  # Response content path — file path text or '=expr'
  headers:  # Response headers — text, number or '=expr'
```

### InfraredTransmit

**Infrared transmit** — Transmit an IR signal.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/infrared_transmit.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `carrierFrequency` | Carrier frequency | text, number or '=expr' |
| `pattern` | Command pattern | text, number or '=expr' |

#### Template

```yaml
- id: infrared_transmit
  block: InfraredTransmit
  onComplete: <next block id>  # OK — next block after this action
  carrierFrequency:  # Carrier frequency — text, number or '=expr'
  pattern:  # Command pattern — text, number or '=expr'
```

### MobileDataEnabled

**Mobile data enabled?** — Check if mobile data is enabled.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/mobile_data_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `subscriptionId` | Subscription id | text, number or '=expr' |

#### Template

```yaml
- id: mobile_data_enabled
  block: MobileDataEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  subscriptionId:  # Subscription id — text, number or '=expr'
```

### MobileDataNetworkType

**Mobile data network type?** — Check the current mobile data network type.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/mobile_data_network_type.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `networkTypes` | Network types | one of: `0x1` Unknown, `0x2` GPRS, `0x4` EDGE, `0x8` UMTS, `0x10` CDMA, `0x20` EVDO revision 0, `0x40` EVDO revision A, `0x80` 1xRTT, `0x100` HSDPA, `0x200` HSUPA, `0x400` HSPA, `0x800` iDen, `0x1000` EVDO revision B, `0x2000` LTE, `0x4000` EHRPD, `0x8000` HSPA+, `0x10000` GSM (Android 7.1+), `0x20000` TD-SCDMA, `0x40000` IWLAN (Android 7.1+), `0x80000` LTE-CA (Android 7.1+), `0x100000` NR (Android 10+) |
| `subscriptionId` | Subscription id | text, number or '=expr' |
| `varNetworkType` | Current network type | variable name (bare word) — output (output) |

#### Template

```yaml
- id: mobile_data_network_type
  block: MobileDataNetworkType
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  networkTypes:  # Network types — 0x1=Unknown, 0x2=GPRS, 0x4=EDGE, 0x8=UMTS, 0x10=CDMA, 0x20=EVDO revision 0, …
  subscriptionId:  # Subscription id — text, number or '=expr'
  varNetworkType:  # Current network type — variable name (bare word) — output
```

### MobileDataSetState

**Mobile data set state** — Enable or disable mobile data.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/mobile_data_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Mobile data | one of: `1` On, `0` Off |
| `subscriptionId` | Subscription id | text, number or '=expr' |

#### Template

```yaml
- id: mobile_data_set_state
  block: MobileDataSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # Mobile data — 1=On, 0=Off
  subscriptionId:  # Subscription id — text, number or '=expr'
```

### NetworkConnected

**Network connected?** — Check if a network (internet) is connected.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/network_connected.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `networkTypes` | Network types | one of: `0x80` Bluetooth, `0x200` Ethernet, `0x1` Mobile, `0x20000` VPN (Android 5+), `0x2` Wi-Fi, `0x40` WiMAX |
| `varNetworkType` | Connected network type | variable name (bare word) — output (output) |

#### Template

```yaml
- id: network_connected
  block: NetworkConnected
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  networkTypes:  # Network types — 0x80=Bluetooth, 0x200=Ethernet, 0x1=Mobile, 0x20000=VPN (Android 5+), 0x2=Wi-Fi, 0x40=WiMAX
  varNetworkType:  # Connected network type — variable name (bare word) — output
```

### NetworkThroughput

**Network throughput?** — Check network throughput.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/network_throughput.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum throughput | text, number or '=expr' |
| `maxLevel` | Maximum throughput | text, number or '=expr' |
| `varLevel` | Current throughput (B/s) | variable name (bare word) — output (output) |
| `direction` | Data direction | one of: `3` Both (upload + download), `1` Download, `2` Upload |
| `networkInterface` | Network interface (Android 12+) | one of: `rmnet*` Mobile all |
| `packageName` | Package | app package name text, e.g. com.android.chrome |

#### Template

```yaml
- id: network_throughput
  block: NetworkThroughput
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum throughput — text, number or '=expr'
  maxLevel:  # Maximum throughput — text, number or '=expr'
  varLevel:  # Current throughput (B/s) — variable name (bare word) — output
  direction:  # Data direction — 3=Both (upload + download), 1=Download, 2=Upload
  networkInterface:  # Network interface (Android 12+) — rmnet*=Mobile all
  packageName:  # Package — app package name text, e.g. com.android.chrome
```

### NetworkType

**Network type?** — Check active network type.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/network_type.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `networkTypes` | Network types | one of: `0x40000000` None, `0x80` Bluetooth, `0x200` Ethernet, `0x1` Mobile, `0x20000` VPN (Android 5+), `0x2` Wi-Fi, `0x40` WiMAX |
| `varNetworkType` | Current network type | variable name (bare word) — output (output) |
| `varNetworkTypeName` | Current network type name | variable name (bare word) — output (output) |

#### Template

```yaml
- id: network_type
  block: NetworkType
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  networkTypes:  # Network types — 0x40000000=None, 0x80=Bluetooth, 0x200=Ethernet, 0x1=Mobile, 0x20000=VPN (Android 5+), 0x2=Wi-Fi, …
  varNetworkType:  # Current network type — variable name (bare word) — output
  varNetworkTypeName:  # Current network type name — variable name (bare word) — output
```

### NfcEnabled

**NFC enabled?** — Check if NFC is enabled.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/nfc_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |

#### Template

```yaml
- id: nfc_enabled
  block: NfcEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
```

### NfcSetState

**NFC set state** — Enable or disable NFC.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/nfc_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | NFC | one of: `1` On, `0` Off |

#### Template

```yaml
- id: nfc_set_state
  block: NfcSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # NFC — 1=On, 0=Off
```

### NfcTagScanned

**NFC tag scanned** — Wait for an NFC tag to be scanned.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/nfc_tag_scanned.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `tagType` | Tag type | one of: `1` Automate, `0` Any |
| `tagId` | Tag id | text, number or '=expr' |
| `content` | Tag content | text, number or '=expr' (output) |
| `varScannedId` | Scanned tag id | variable name (bare word) — output (output) |
| `varScannedContent` | Scanned tag content | variable name (bare word) — output (output) |

#### Template

```yaml
- id: nfc_tag_scanned
  block: NfcTagScanned
  onComplete: <next block id>  # OK — next block after this action
  tagType:  # Tag type — 1=Automate, 0=Any
  tagId:  # Tag id — text, number or '=expr'
  content:  # Tag content — text, number or '=expr'
  varScannedId:  # Scanned tag id — variable name (bare word) — output
  varScannedContent:  # Scanned tag content — variable name (bare word) — output
```

### NfcTagWrite

**NFC tag write** — Write content to an NFC tag.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/nfc_tag_write.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `content` | Tag content | text, number or '=expr' |
| `ndefType` | NDEF type | one of: `urn:nfc:ext:com.llamalab.automate.v2:externaltype` Automate, `urn:nfc:wkt:T` Text, `urn:nfc:wkt:U` URI |
| `varWrittenId` | Written tag id | variable name (bare word) — output (output) |

#### Template

```yaml
- id: nfc_tag_write
  block: NfcTagWrite
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  content:  # Tag content — text, number or '=expr'
  ndefType:  # NDEF type — urn:nfc:ext:com.llamalab.automate.v2:externaltype=Automate, urn:nfc:wkt:T=Text, urn:nfc:wkt:U=URI
  varWrittenId:  # Written tag id — variable name (bare word) — output
```

### NsdDiscover

**Network service discover** — Discover network application services.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/nsd_discover.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `serviceName` | Service name | text, number or '=expr' |
| `serviceType` | Service type | one of: `_adb._tcp` Android Debug Bridge (ADB), `_adb-tls-connect._tcp` Android Debug Bridge (ADB) over TLS, `_caldav._tcp` Calendaring Extensions to WebDAV (CalDAV), `_caldavs._tcp` Calendaring Extensions to WebDAV (CalDAV) over TLS, `_carddav._tcp` vCard Extensions to WebDAV (CardDAV), `_carddavs._tcp` vCard Extensions to WebDAV (CardDAV) over TLS, `_ftp._tcp` File Transfer Protocol (FTP), `_ftps._tcp` File Transfer Protocol (FTP) over TLS/SSL, `_http._tcp` Hypertext Transfer Protocol (HTTP), `_https._tcp` Hypertext Transfer Protocol (HTTP) over TLS/SSL, `_imap._tcp` Internet Message Access Protocol (IMAP), `_imaps._tcp` Internet Message Access Protocol (IMAP) over TLS, `_ipp._tcp` Internet Printing Protocol, `_ipps._tcp` Internet Printing Protocol over HTTPS, `_irc._tcp` Internet Relay Chat Protocol (IRC), `_nfs._tcp` Network File System, `_ntp._udp` Network Time Protocol (NTP), `_personal-agent._tcp` Personal Agent, `_postgresql._tcp` PostgreSQL Database, `_sftp._tcp` Simple File Transfer Protocol (SFTP), `_smb._tcp` Server Message Block (SMB) over TCP/IP, `_smtp._tcp` Simple Mail Transfer (SMTP), `_ssh._tcp` Secure Shell (SSH), `_telnet._tcp` Telnet, `_webdav._tcp` Web Distributed Authoring and Versioning (WebDAV), `_webdavs._tcp` Web Distributed Authoring and Versioning (WebDAV) over SSL/TLS, `_airdrop._tcp` Apple AirDrop, `_airplay._tcp` Apple AirPlay, `_airport._tcp` Apple AirPort, `_amzn-wplay._tcp` Amazon FireTV, `_androidtvremote._tcp` Android TV, `_googlecast._tcp` Google Cast, `_rsp._tcp` Roku Server Protocol, `_spotify-connect._tcp` Spotify Connect |
| `protocolType` |  | text, number or '=expr' |
| `resultLimit` | Maximum results | text, number or '=expr' |
| `duration` | Maximum duration | number of seconds or '=expr' |
| `varFoundServiceNames` | Array of service names | variable name (bare word) — output (output) |
| `varResolvedHosts` | Array of service hosts | variable name (bare word) — output (output) |
| `varResolvedPorts` | Array of service ports | variable name (bare word) — output (output) |
| `varResolvedAttributes` | Array of service attributes (Android 5+) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: nsd_discover
  block: NsdDiscover
  onComplete: <next block id>  # OK — next block after this action
  serviceName:  # Service name — text, number or '=expr'
  serviceType:  # Service type — _adb._tcp=Android Debug Bridge (ADB), _adb-tls-connect._tcp=Android Debug Bridge (ADB) over TLS, _caldav._tcp=Calendaring Extensions to WebDAV (CalDAV), _caldavs._tcp=Calendaring Extensions to WebDAV (CalDAV) over TLS, _carddav._tcp=vCard Extensions to WebDAV (CardDAV), _carddavs._tcp=vCard Extensions to WebDAV (CardDAV) over TLS, …
  protocolType:  #  — text, number or '=expr'
  resultLimit:  # Maximum results — text, number or '=expr'
  duration:  # Maximum duration — number of seconds or '=expr'
  varFoundServiceNames:  # Array of service names — variable name (bare word) — output
  varResolvedHosts:  # Array of service hosts — variable name (bare word) — output
  varResolvedPorts:  # Array of service ports — variable name (bare word) — output
  varResolvedAttributes:  # Array of service attributes (Android 5+) — variable name (bare word) — output
```

### Ping

**Ping** — Check if a host is reachable.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/ping.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `host` | Hostname or IP address | text, number or '=expr' |
| `protocol` | Protocol | one of: `4` IPv4, `6` IPv6 |
| `networkInterface` | Network interface (Android 5+) | one of: `0` Mobile, `1` Wi-Fi, `2` Bluetooth, `3` Ethernet (Android 5+), `4` VPN (Android 5+), `5` Wi-Fi Aware (Android 8+), `6` LoWPAN (Android 8.1+), `8` USB (Android 12+), `9` Thread (Android 14+), `10` Satellite (Android 15+) |
| `ttl` | Maximum hops | text, number or '=expr' |
| `timeout` | Timeout | number of seconds or '=expr' |

#### Template

```yaml
- id: ping
  block: Ping
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  host:  # Hostname or IP address — text, number or '=expr'
  protocol:  # Protocol — 4=IPv4, 6=IPv6
  networkInterface:  # Network interface (Android 5+) — 0=Mobile, 1=Wi-Fi, 2=Bluetooth, 3=Ethernet (Android 5+), 4=VPN (Android 5+), 5=Wi-Fi Aware (Android 8+), …
  ttl:  # Maximum hops — text, number or '=expr'
  timeout:  # Timeout — number of seconds or '=expr'
```

### RestrictBackgroundDataEnabled

**Restrict background data enabled?** — Check if restrict background data is enabled.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/restrict_background_data_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |

#### Template

```yaml
- id: restrict_background_data_enabled
  block: RestrictBackgroundDataEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
```

### RestrictBackgroundDataSetState

**Restrict background data set state** — Enable or disable restrict background data.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/restrict_background_data_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Restrict background data | one of: `1` On, `0` Off |

#### Template

```yaml
- id: restrict_background_data_set_state
  block: RestrictBackgroundDataSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # Restrict background data — 1=On, 0=Off
```

### UsbConfigured

**USB configured?** — Check if and how USB is currently configured, e.g. for MTP or PTP.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/usb_configured.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `functions` | Configurations | one of: `0x0` No data transfer, `0x1` ADB, `0x2` Accessory, `0x4` File transfer, `0x8` MIDI (Android 6+), `0x10` PTP, `0x20` USB tethering, `0x40` Audio source, `0x80` Webcam (Android 14+), `0x400` NCM (Android 11+) |
| `varCurrentFunctions` | Current configurations | variable name (bare word) — output (output) |

#### Template

```yaml
- id: usb_configured
  block: UsbConfigured
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  functions:  # Configurations — 0x0=No data transfer, 0x1=ADB, 0x2=Accessory, 0x4=File transfer, 0x8=MIDI (Android 6+), 0x10=PTP, …
  varCurrentFunctions:  # Current configurations — variable name (bare word) — output
```

### UsbDeviceAttached

**USB device attached?** — Check if a USB device is attached.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/usb_device_attached.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `deviceProductId` | Device product id | text, number or '=expr' |
| `deviceProductName` | Device product name (Android 5+) | text, number or '=expr' |
| `deviceVendorId` | Device vendor id | text, number or '=expr' |
| `deviceManufacturerName` | Device manufacturer name (Android 5+) | text, number or '=expr' |
| `deviceClass` | Device type | one of: `0x0` Interface Descriptors, `0x1` Audio, `0x2` Communications and CDC Control, `0x3` Human Interface Device (HID), `0x5` Physical, `0x6` Still Imaging, `0x7` Printer, `0x8` Mass Storage, `0x9` Hub, `0xa` CDC-Data, `0xb` Smart Card, `0xd` Content Security, `0xe` Video, `0xf` Personal Healthcare, `0x10` Audio/Video Devices, `0x11` Billboard Device, `0x12` USB Type-C Bridge Device, `0x13` USB Bulk Display Protocol Device, `0x14` MCTP over USB Protocol Endpoint Device, `0x3c` I3C Device, `0xdc` Diagnostic Device, `0xe0` Wireless Controller, `0xef` Miscellaneous, `0xfe` Application Specific, `0xff` Vendor Specific |
| `deviceSubclass` | Device subtype | text, number or '=expr' |
| `varAttachedDeviceProductId` | Attached device product id | variable name (bare word) — output (output) |
| `varAttachedDeviceProductName` | Attached device product name (Android 5+) | variable name (bare word) — output (output) |
| `varAttachedDeviceVendorId` | Attached device vendor id | variable name (bare word) — output (output) |
| `varAttachedDeviceManufacturerName` | Attached manufacturer name (Android 5+) | variable name (bare word) — output (output) |
| `varAttachedDeviceClass` | Attached device type | variable name (bare word) — output (output) |
| `varAttachedDeviceSubclass` | Attached device subtype | variable name (bare word) — output (output) |

#### Template

```yaml
- id: usb_device_attached
  block: UsbDeviceAttached
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  deviceProductId:  # Device product id — text, number or '=expr'
  deviceProductName:  # Device product name (Android 5+) — text, number or '=expr'
  deviceVendorId:  # Device vendor id — text, number or '=expr'
  deviceManufacturerName:  # Device manufacturer name (Android 5+) — text, number or '=expr'
  deviceClass:  # Device type — 0x0=Interface Descriptors, 0x1=Audio, 0x2=Communications and CDC Control, 0x3=Human Interface Device (HID), 0x5=Physical, 0x6=Still Imaging, …
  deviceSubclass:  # Device subtype — text, number or '=expr'
  varAttachedDeviceProductId:  # Attached device product id — variable name (bare word) — output
  varAttachedDeviceProductName:  # Attached device product name (Android 5+) — variable name (bare word) — output
  varAttachedDeviceVendorId:  # Attached device vendor id — variable name (bare word) — output
  varAttachedDeviceManufacturerName:  # Attached manufacturer name (Android 5+) — variable name (bare word) — output
  varAttachedDeviceClass:  # Attached device type — variable name (bare word) — output
  varAttachedDeviceSubclass:  # Attached device subtype — variable name (bare word) — output
```

### UsbFunctionSet

**USB configuration set** — Set current USB configuration, e.g. to use MTP or PTP.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/usb_function_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `function` | Configuration | one of: `0x0` No data transfer, `0x4` File transfer, `0x8` MIDI (Android 6+), `0x10` PTP, `0x20` USB tethering, `0x80` Webcam (Android 14+) |

#### Template

```yaml
- id: usb_function_set
  block: UsbFunctionSet
  onComplete: <next block id>  # OK — next block after this action
  function:  # Configuration — 0x0=No data transfer, 0x4=File transfer, 0x8=MIDI (Android 6+), 0x10=PTP, 0x20=USB tethering, 0x80=Webcam (Android 14+)
```

### UsbTetherEnabled

**USB tethering enabled?** — Check if USB tethering is enabled.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/usb_tether_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |

#### Template

```yaml
- id: usb_tether_enabled
  block: UsbTetherEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
```

### UsbTetherSetState

**USB tethering set state** — Enable or disable USB tethering.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/usb_tether_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | USB tethering | one of: `1` On, `0` Off |

#### Template

```yaml
- id: usb_tether_set_state
  block: UsbTetherSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # USB tethering — 1=On, 0=Off
```

### WakeOnLanSend

**Wake-on-LAN send** — Send a Wake-on-LAN packet.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wake_on_lan_send.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `networkInterface` | Network interface (Android 5+) | one of: `0` Mobile, `1` Wi-Fi, `2` Bluetooth, `3` Ethernet (Android 5+), `4` VPN (Android 5+), `5` Wi-Fi Aware (Android 8+), `6` LoWPAN (Android 8.1+), `8` USB (Android 12+), `9` Thread (Android 14+), `10` Satellite (Android 15+) |
| `host` | Hostname or IP address | text, number or '=expr' |
| `port` | Port | text, number or '=expr' |
| `macAddress` | MAC address | text, number or '=expr' |
| `account` | SecureOn account | text, number or '=expr' |

#### Template

```yaml
- id: wake_on_lan_send
  block: WakeOnLanSend
  onComplete: <next block id>  # OK — next block after this action
  networkInterface:  # Network interface (Android 5+) — 0=Mobile, 1=Wi-Fi, 2=Bluetooth, 3=Ethernet (Android 5+), 4=VPN (Android 5+), 5=Wi-Fi Aware (Android 8+), …
  host:  # Hostname or IP address — text, number or '=expr'
  port:  # Port — text, number or '=expr'
  macAddress:  # MAC address — text, number or '=expr'
  account:  # SecureOn account — text, number or '=expr'
```

### WifiApClientsConnected

**Wi-Fi hotspot clients connected** — Get information about clients connected to Wi-Fi hotspot.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wifi_ap_clients_connected.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `varClientCount` | Client count | variable name (bare word) — output (output) |
| `varClientMacAccesses` | Array of clients MAC addresses (Android 11+) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: wifi_ap_clients_connected
  block: WifiApClientsConnected
  onComplete: <next block id>  # OK — next block after this action
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  varClientCount:  # Client count — variable name (bare word) — output
  varClientMacAccesses:  # Array of clients MAC addresses (Android 11+) — variable name (bare word) — output
```

### WifiApEnabled

**Wi-Fi hotspot enabled?** — Check if Wi-Fi hotspot is enabled.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wifi_ap_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |

#### Template

```yaml
- id: wifi_ap_enabled
  block: WifiApEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
```

### WifiApSetState

**Wi-Fi hotspot set state** — Enable or disable Wi-Fi hotspot.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wifi_ap_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Wi-Fi hotspot | one of: `1` On, `0` Off; app default `1` |

#### Template

```yaml
- id: wifi_ap_set_state
  block: WifiApSetState
  onComplete: <next block id>  # OK — next block after this action
  state: 1  # Wi-Fi hotspot — 1=On, 0=Off
```

### WifiEnabled

**Wi-Fi enabled?** — Check if Wi-Fi is enabled.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wifi_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |

#### Template

```yaml
- id: wifi_enabled
  block: WifiEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
```

### WifiNetworkConnect

**Wi-Fi network connect** — Connect to a Wi-Fi network.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wifi_network_connect.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When connected; app default `0` |
| `ssid` | Network name (SSID) | text, number or '=expr' |
| `bssid` | Network address (BSSID) | text, number or '=expr' |
| `account` | Passkey account | text, number or '=expr' |
| `disableOthers` | Exclusive | true/false (stored as 1/0) or '=expr' |
| `addNetwork` | Add network | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: wifi_network_connect
  block: WifiNetworkConnect
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 0  # Proceed — 0=Immediately, 1=When connected
  ssid:  # Network name (SSID) — text, number or '=expr'
  bssid:  # Network address (BSSID) — text, number or '=expr'
  account:  # Passkey account — text, number or '=expr'
  disableOthers:  # Exclusive — true/false (stored as 1/0) or '=expr'
  addNetwork:  # Add network — true/false (stored as 1/0) or '=expr'
```

### WifiNetworkConnected

**Wi-Fi network connected?** — Check if Wi-Fi is connected to an access point.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wifi_network_connected.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `ssid` | Network name (SSID) | text, number or '=expr' |
| `bssid` | Network address (BSSID) | text, number or '=expr' |
| `varConnectedSsid` | Connected network name (SSID) | variable name (bare word) — output (output) |
| `varConnectedBssid` | Connected network address (BSSID) | variable name (bare word) — output (output) |
| `varConnectedCapabilities` | Connected network security (Android 9-) | variable name (bare word) — output (output) |
| `varConnectedLinkSpeed` | Connected network link speed (bit/s) | variable name (bare word) — output (output) |
| `varConnectedFrequency` | Connected network frequency (Hz) | variable name (bare word) — output (output) |
| `varConnectedIpAddress` | Connected as IP address | variable name (bare word) — output (output) |

#### Template

```yaml
- id: wifi_network_connected
  block: WifiNetworkConnected
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  ssid:  # Network name (SSID) — text, number or '=expr'
  bssid:  # Network address (BSSID) — text, number or '=expr'
  varConnectedSsid:  # Connected network name (SSID) — variable name (bare word) — output
  varConnectedBssid:  # Connected network address (BSSID) — variable name (bare word) — output
  varConnectedCapabilities:  # Connected network security (Android 9-) — variable name (bare word) — output
  varConnectedLinkSpeed:  # Connected network link speed (bit/s) — variable name (bare word) — output
  varConnectedFrequency:  # Connected network frequency (Hz) — variable name (bare word) — output
  varConnectedIpAddress:  # Connected as IP address — variable name (bare word) — output
```

### WifiNetworkPick

**Wi-Fi network pick?** — Let user pick a nearby Wi-Fi network.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wifi_network_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `security` | Network security | one of: `0` No security, `0x1` WPA, `0x2` WPA2, `0x4` WEP |
| `varSsid` | Picked network name (SSID) | variable name (bare word) — output (output) |
| `varBssid` | Picked network address (BSSID) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: wifi_network_pick
  block: WifiNetworkPick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  security:  # Network security — 0=No security, 0x1=WPA, 0x2=WPA2, 0x4=WEP
  varSsid:  # Picked network name (SSID) — variable name (bare word) — output
  varBssid:  # Picked network address (BSSID) — variable name (bare word) — output
```

### WifiNetworkScan

**Wi-Fi network scan** — Scan for nearby Wi-Fi networks.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wifi_network_scan.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When complete; app default `1` |
| `security` | Network security | one of: `0` No security, `0x1` WPA, `0x2` WPA2, `0x4` WEP |
| `configuredOnly` | Configured networks | true/false (stored as 1/0) or '=expr' |
| `passive` | Passive | true/false (stored as 1/0) or '=expr' |
| `varNetworkSsids` | Array of network names (SSID) | variable name (bare word) — output (output) |
| `varNetworkBssids` | Array of network addresses (BSSID) | variable name (bare word) — output (output) |
| `varNetworkCapabilities` | Array of network security | variable name (bare word) — output (output) |
| `varNetworkRssis` | Array of signal strengths (dBm) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: wifi_network_scan
  block: WifiNetworkScan
  onComplete: <next block id>  # OK — next block after this action
  continuity: 1  # Proceed — 0=Immediately, 1=When complete
  security:  # Network security — 0=No security, 0x1=WPA, 0x2=WPA2, 0x4=WEP
  configuredOnly:  # Configured networks — true/false (stored as 1/0) or '=expr'
  passive:  # Passive — true/false (stored as 1/0) or '=expr'
  varNetworkSsids:  # Array of network names (SSID) — variable name (bare word) — output
  varNetworkBssids:  # Array of network addresses (BSSID) — variable name (bare word) — output
  varNetworkCapabilities:  # Array of network security — variable name (bare word) — output
  varNetworkRssis:  # Array of signal strengths (dBm) — variable name (bare word) — output
```

### WifiSetState

**Wi-Fi set state** — Enable or disable Wi-Fi.  
Group: Connectivity · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wifi_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Wi-Fi | one of: `1` On, `0` Off; app default `1` |

#### Template

```yaml
- id: wifi_set_state
  block: WifiSetState
  onComplete: <next block id>  # OK — next block after this action
  state: 1  # Wi-Fi — 1=On, 0=Off
```

### WifiSignalLevel

**Wi-Fi signal strength?** — Check Wi-Fi signal strength.  
Group: Connectivity · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wifi_signal_level.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum signal strength | text, number or '=expr' |
| `maxLevel` | Maximum signal strength | text, number or '=expr' |
| `varLevel` | Current signal strength | variable name (bare word) — output (output) |

#### Template

```yaml
- id: wifi_signal_level
  block: WifiSignalLevel
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum signal strength — text, number or '=expr'
  maxLevel:  # Maximum signal strength — text, number or '=expr'
  varLevel:  # Current signal strength — variable name (bare word) — output
```

## Messaging

### CloudMessageReceive

**Cloud message receive** — Await an incoming cloud message.  
Group: Messaging · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/cloud_message_receive.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `toAccount` | To Google account | text, number or '=expr' |
| `cipherAccount` | Cipher account | text, number or '=expr' |
| `varFromAccount` | From Google account | variable name (bare word) — output (output) |
| `varFromDevice` | From device | variable name (bare word) — output (output) |
| `varPayload` | Payload | variable name (bare word) — output (output) |

#### Template

```yaml
- id: cloud_message_receive
  block: CloudMessageReceive
  onComplete: <next block id>  # OK — next block after this action
  toAccount:  # To Google account — text, number or '=expr'
  cipherAccount:  # Cipher account — text, number or '=expr'
  varFromAccount:  # From Google account — variable name (bare word) — output
  varFromDevice:  # From device — variable name (bare word) — output
  varPayload:  # Payload — variable name (bare word) — output
```

### CloudMessageSend

**Cloud message send** — Send a cloud message.  
Group: Messaging · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/cloud_message_send.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When sent; app default `0` |
| `fromAccount` | From Google account | text, number or '=expr' |
| `cipherAccount` | Cipher account | text, number or '=expr' |
| `toAccount` | To Google account | text, number or '=expr' |
| `toDevice` | To device | text, number or '=expr' |
| `highPriority` | Priority | true/false (stored as 1/0) or '=expr' |
| `payload` | Payload | text, number or '=expr' |

#### Template

```yaml
- id: cloud_message_send
  block: CloudMessageSend
  onComplete: <next block id>  # OK — next block after this action
  continuity: 0  # Proceed — 0=Immediately, 1=When sent
  fromAccount:  # From Google account — text, number or '=expr'
  cipherAccount:  # Cipher account — text, number or '=expr'
  toAccount:  # To Google account — text, number or '=expr'
  toDevice:  # To device — text, number or '=expr'
  highPriority:  # Priority — true/false (stored as 1/0) or '=expr'
  payload:  # Payload — text, number or '=expr'
```

### ComposeEmail

**Compose e-mail** — Compose an e-mail in the default mail app.  
Group: Messaging · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/compose_email.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `to` | To | text, number or '=expr' |
| `cc` | Cc | text, number or '=expr' |
| `bcc` | Bcc | text, number or '=expr' |
| `subject` | Subject | text, number or '=expr' |
| `message` | Message | text, number or '=expr' |
| `attachments` | Attachment | file path text or '=expr' |
| `packageName` | Package | app package name text, e.g. com.android.chrome |

#### Template

```yaml
- id: compose_email
  block: ComposeEmail
  onComplete: <next block id>  # OK — next block after this action
  to:  # To — text, number or '=expr'
  cc:  # Cc — text, number or '=expr'
  bcc:  # Bcc — text, number or '=expr'
  subject:  # Subject — text, number or '=expr'
  message:  # Message — text, number or '=expr'
  attachments:  # Attachment — file path text or '=expr'
  packageName:  # Package — app package name text, e.g. com.android.chrome
```

### ComposeMms

**Compose MMS** — Compose an MMS in the default messaging app.  
Group: Messaging · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/compose_mms.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `phoneNumber` | Phone number | text, number or '=expr' |
| `subject` | Subject | text, number or '=expr' |
| `message` | Message | text, number or '=expr' |
| `attachment` | Attachment | file path text or '=expr' |
| `packageName` | Package | app package name text, e.g. com.android.chrome |

#### Template

```yaml
- id: compose_mms
  block: ComposeMms
  onComplete: <next block id>  # OK — next block after this action
  phoneNumber:  # Phone number — text, number or '=expr'
  subject:  # Subject — text, number or '=expr'
  message:  # Message — text, number or '=expr'
  attachment:  # Attachment — file path text or '=expr'
  packageName:  # Package — app package name text, e.g. com.android.chrome
```

### ComposeSms

**Compose SMS** — Compose an SMS in the default messaging app.  
Group: Messaging · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/compose_sms.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `phoneNumber` | Phone number | text, number or '=expr' |
| `message` | Message | text, number or '=expr' |
| `packageName` | Package | app package name text, e.g. com.android.chrome |

#### Template

```yaml
- id: compose_sms
  block: ComposeSms
  onComplete: <next block id>  # OK — next block after this action
  phoneNumber:  # Phone number — text, number or '=expr'
  message:  # Message — text, number or '=expr'
  packageName:  # Package — app package name text, e.g. com.android.chrome
```

### EmailSend

**E-mail send** — Send an e-mail without user interaction.  
Group: Messaging · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/email_send.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `to` | To | text, number or '=expr' |
| `cc` | Cc | text, number or '=expr' |
| `bcc` | Bcc | text, number or '=expr' |
| `subject` | Subject | text, number or '=expr' |
| `message` | Message | text, number or '=expr' |
| `attachments` | Attachment | file path text or '=expr' |
| `from` | From | text, number or '=expr' |
| `host` | Hostname or IP address | text, number or '=expr' |
| `port` | Port | text, number or '=expr' |
| `security` | Connection security | one of: `0` None, `1` STARTTLS, `2` SSL/TLS |
| `trust` | Certificate | true/false (stored as 1/0) or '=expr' |
| `account` | Log in account | text, number or '=expr' |

#### Template

```yaml
- id: email_send
  block: EmailSend
  onComplete: <next block id>  # OK — next block after this action
  to:  # To — text, number or '=expr'
  cc:  # Cc — text, number or '=expr'
  bcc:  # Bcc — text, number or '=expr'
  subject:  # Subject — text, number or '=expr'
  message:  # Message — text, number or '=expr'
  attachments:  # Attachment — file path text or '=expr'
  from:  # From — text, number or '=expr'
  host:  # Hostname or IP address — text, number or '=expr'
  port:  # Port — text, number or '=expr'
  security:  # Connection security — 0=None, 1=STARTTLS, 2=SSL/TLS
  trust:  # Certificate — true/false (stored as 1/0) or '=expr'
  account:  # Log in account — text, number or '=expr'
```

### GmailSend

**Gmail send** — Send a Gmail without user interaction.  
Group: Messaging · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/gmail_send.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `to` | To | text, number or '=expr' |
| `cc` | Cc | text, number or '=expr' |
| `bcc` | Bcc | text, number or '=expr' |
| `subject` | Subject | text, number or '=expr' |
| `message` | Message | text, number or '=expr' |
| `attachments` | Attachment | file path text or '=expr' |
| `account` | Pick account | text, number or '=expr' |

#### Template

```yaml
- id: gmail_send
  block: GmailSend
  onComplete: <next block id>  # OK — next block after this action
  to:  # To — text, number or '=expr'
  cc:  # Cc — text, number or '=expr'
  bcc:  # Bcc — text, number or '=expr'
  subject:  # Subject — text, number or '=expr'
  message:  # Message — text, number or '=expr'
  attachments:  # Attachment — file path text or '=expr'
  account:  # Pick account — text, number or '=expr'
```

### GmailUnreadCount

**Gmail unread count** — Get Gmail unread conversation count.  
Group: Messaging · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/gmail_unread_count.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed, `2` When increased; app default `2` |
| `account` | Google account | text, number or '=expr' |
| `inbox` | Inbox | one of: `^i` Regular inbox, `^iim` Priority inbox |
| `varUnreadCount` | Unread count | variable name (bare word) — output (output) |

#### Template

```yaml
- id: gmail_unread_count
  block: GmailUnreadCount
  onComplete: <next block id>  # OK — next block after this action
  continuity: 2  # Proceed — 0=Immediately, 1=When changed, 2=When increased
  account:  # Google account — text, number or '=expr'
  inbox:  # Inbox — ^i=Regular inbox, ^iim=Priority inbox
  varUnreadCount:  # Unread count — variable name (bare word) — output
```

### MmsSend

**MMS send** — Send an MMS without user interaction.  
Group: Messaging · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/mms_send.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `phoneNumber` | Phone number | text, number or '=expr' |
| `subscriptionId` | Subscription id | text, number or '=expr' |
| `subject` | Subject | text, number or '=expr' |
| `message` | Message | text, number or '=expr' |
| `attachment` | Attachment | file path text or '=expr' |
| `hidden` | Hidden (deprecated) | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: mms_send
  block: MmsSend
  onComplete: <next block id>  # OK — next block after this action
  phoneNumber:  # Phone number — text, number or '=expr'
  subscriptionId:  # Subscription id — text, number or '=expr'
  subject:  # Subject — text, number or '=expr'
  message:  # Message — text, number or '=expr'
  attachment:  # Attachment — file path text or '=expr'
  hidden:  # Hidden (deprecated) — true/false (stored as 1/0) or '=expr'
```

### SmsReceived

**SMS received** — Await an incoming SMS.  
Group: Messaging · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/sms_received.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `phoneNumber` | Phone number | text, number or '=expr' |
| `subscriptionId` | Subscription id | text, number or '=expr' |
| `varPhoneNumber` | Sender phone number | variable name (bare word) — output (output) |
| `varSubscriptionId` | Used subscription id | variable name (bare word) — output (output) |
| `varMessage` | Message | variable name (bare word) — output (output) |
| `varTimestamp` | Timestamp sent | variable name (bare word) — output (output) |

#### Template

```yaml
- id: sms_received
  block: SmsReceived
  onComplete: <next block id>  # OK — next block after this action
  phoneNumber:  # Phone number — text, number or '=expr'
  subscriptionId:  # Subscription id — text, number or '=expr'
  varPhoneNumber:  # Sender phone number — variable name (bare word) — output
  varSubscriptionId:  # Used subscription id — variable name (bare word) — output
  varMessage:  # Message — variable name (bare word) — output
  varTimestamp:  # Timestamp sent — variable name (bare word) — output
```

### SmsSend

**SMS send** — Send an SMS without user interaction.  
Group: Messaging · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/sms_send.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When sent, `2` When delivered; app default `0` |
| `phoneNumber` | Phone number | text, number or '=expr' |
| `subscriptionId` | Subscription id | text, number or '=expr' |
| `message` | Message | text, number or '=expr' |
| `multipartLimit` | Multipart limit | text, number or '=expr' |
| `hidden` | Hidden (deprecated) | true/false (stored as 1/0) or '=expr' |
| `varMultipartCount` | Number of parts | variable name (bare word) — output (output) |

#### Template

```yaml
- id: sms_send
  block: SmsSend
  onComplete: <next block id>  # OK — next block after this action
  continuity: 0  # Proceed — 0=Immediately, 1=When sent, 2=When delivered
  phoneNumber:  # Phone number — text, number or '=expr'
  subscriptionId:  # Subscription id — text, number or '=expr'
  message:  # Message — text, number or '=expr'
  multipartLimit:  # Multipart limit — text, number or '=expr'
  hidden:  # Hidden (deprecated) — true/false (stored as 1/0) or '=expr'
  varMultipartCount:  # Number of parts — variable name (bare word) — output
```

### SmsSent

**SMS sent** — Await an outgoing SMS.  
Group: Messaging · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/sms_sent.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `phoneNumber` | Phone number | text, number or '=expr' |
| `subscriptionId` | Subscription id | text, number or '=expr' |
| `varPhoneNumber` | Recipient phone number | variable name (bare word) — output (output) |
| `varSubscriptionId` | Used subscription id | variable name (bare word) — output (output) |
| `varMessage` | Message | variable name (bare word) — output (output) |
| `varTimestamp` | Timestamp sent | variable name (bare word) — output (output) |

#### Template

```yaml
- id: sms_sent
  block: SmsSent
  onComplete: <next block id>  # OK — next block after this action
  phoneNumber:  # Phone number — text, number or '=expr'
  subscriptionId:  # Subscription id — text, number or '=expr'
  varPhoneNumber:  # Recipient phone number — variable name (bare word) — output
  varSubscriptionId:  # Used subscription id — variable name (bare word) — output
  varMessage:  # Message — variable name (bare word) — output
  varTimestamp:  # Timestamp sent — variable name (bare word) — output
```

## Telephony

### CallAnswer

**Call answer** — Answer an incoming (ringing) call.  
Group: Telephony · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/call_answer.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |

#### Template

```yaml
- id: call_answer
  block: CallAnswer
  onComplete: <next block id>  # OK — next block after this action
```

### CallEnd

**Call end** — End an ongoing or ringing call.  
Group: Telephony · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/call_end.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |

#### Template

```yaml
- id: call_end
  block: CallEnd
  onComplete: <next block id>  # OK — next block after this action
```

### CallIncoming

**Call incoming** — Await an incoming call.  
Group: Telephony · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/call_incoming.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `1` When ringing, `2` When answered, `3` When missed, `0` When hung up; app default `1` |
| `phoneNumber` | Phone number | text, number or '=expr' |
| `subscriptionId` | Subscription id | text, number or '=expr' |
| `varPhoneNumber` | Caller phone number | variable name (bare word) — output (output) |
| `varSubscriptionId` | Used subscription id | variable name (bare word) — output (output) |

#### Template

```yaml
- id: call_incoming
  block: CallIncoming
  onComplete: <next block id>  # OK — next block after this action
  continuity: 1  # Proceed — 1=When ringing, 2=When answered, 3=When missed, 0=When hung up
  phoneNumber:  # Phone number — text, number or '=expr'
  subscriptionId:  # Subscription id — text, number or '=expr'
  varPhoneNumber:  # Caller phone number — variable name (bare word) — output
  varSubscriptionId:  # Used subscription id — variable name (bare word) — output
```

### CallNumber

**Call number** — Make a phone call without user interaction.  
Group: Telephony · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/call_number.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `phoneNumber` | Phone number | text, number or '=expr' |
| `subscriptionId` | Subscription id | text, number or '=expr' |
| `simSlotIndex` | SIM slot | text, number or '=expr' |
| `flags` | Flags | one of: `0x1` Start with speakerphone (Android 5+), `0x2` Start with RTT (Android 8+) |

#### Template

```yaml
- id: call_number
  block: CallNumber
  onComplete: <next block id>  # OK — next block after this action
  phoneNumber:  # Phone number — text, number or '=expr'
  subscriptionId:  # Subscription id — text, number or '=expr'
  simSlotIndex:  # SIM slot — text, number or '=expr'
  flags:  # Flags — 0x1=Start with speakerphone (Android 5+), 0x2=Start with RTT (Android 8+)
```

### CallOutgoing

**Call outgoing** — Await an outgoing call.  
Group: Telephony · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/call_outgoing.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `2` When dialing, `0` When hung up; app default `2` |
| `phoneNumber` | Phone number | text, number or '=expr' |
| `subscriptionId` | Subscription id | text, number or '=expr' |
| `varPhoneNumber` | Called phone number | variable name (bare word) — output (output) |
| `varSubscriptionId` | Used subscription id | variable name (bare word) — output (output) |

#### Template

```yaml
- id: call_outgoing
  block: CallOutgoing
  onComplete: <next block id>  # OK — next block after this action
  continuity: 2  # Proceed — 2=When dialing, 0=When hung up
  phoneNumber:  # Phone number — text, number or '=expr'
  subscriptionId:  # Subscription id — text, number or '=expr'
  varPhoneNumber:  # Called phone number — variable name (bare word) — output
  varSubscriptionId:  # Used subscription id — variable name (bare word) — output
```

### CallScreening

**Call screening** — Screen incoming call.  
Group: Telephony · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/call_screening.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `phoneNumber` | Phone number | text, number or '=expr' |
| `verificationStatus` | Verification status | one of: `0x1` Unverified, `0x2` Passed, `0x4` Failed |
| `varPhoneNumber` | Caller phone number | variable name (bare word) — output (output) |
| `varVerificationStatus` | Caller verification status | variable name (bare word) — output (output) |

#### Template

```yaml
- id: call_screening
  block: CallScreening
  onComplete: <next block id>  # OK — next block after this action
  phoneNumber:  # Phone number — text, number or '=expr'
  verificationStatus:  # Verification status — 0x1=Unverified, 0x2=Passed, 0x4=Failed
  varPhoneNumber:  # Caller phone number — variable name (bare word) — output
  varVerificationStatus:  # Caller verification status — variable name (bare word) — output
```

### CallScreeningResponse

**Call screening response** — Accept or block a screened call.  
Group: Telephony · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/call_screening_response.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `action` | Action | one of: `0` Allow, `1` Block, `2` Reject |
| `silence` | Silence | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: call_screening_response
  block: CallScreeningResponse
  onComplete: <next block id>  # OK — next block after this action
  action:  # Action — 0=Allow, 1=Block, 2=Reject
  silence:  # Silence — true/false (stored as 1/0) or '=expr'
```

### CallState

**Call state?** — Check cellular call state.  
Group: Telephony · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/call_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `state` | State | one of: `0` Idle, `1` Ringing, `2` Off-hook |
| `subscriptionId` | Subscription id | text, number or '=expr' |

#### Template

```yaml
- id: call_state
  block: CallState
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  state:  # State — 0=Idle, 1=Ringing, 2=Off-hook
  subscriptionId:  # Subscription id — text, number or '=expr'
```

### CellSignalLevel

**Cell signal strength?** — Check cellular signal strength.  
Group: Telephony · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/cell_signal_level.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum signal strength | text, number or '=expr' |
| `maxLevel` | Maximum signal strength | text, number or '=expr' |
| `varLevel` | Current signal strength | variable name (bare word) — output (output) |
| `subscriptionId` | Subscription id | text, number or '=expr' |

#### Template

```yaml
- id: cell_signal_level
  block: CellSignalLevel
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum signal strength — text, number or '=expr'
  maxLevel:  # Maximum signal strength — text, number or '=expr'
  varLevel:  # Current signal strength — variable name (bare word) — output
  subscriptionId:  # Subscription id — text, number or '=expr'
```

### CellSiteNear

**Cell tower near?** — Check nearby cell towers.  
Group: Telephony · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/cell_site_near.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `matchCells` | Cell towers | text, number or '=expr' |
| `subscriptionId` | Subscription id | text, number or '=expr' |
| `connectionStatus` | Connection status (Android 9+) | one of: `0x1` None, `0x2` Primary serving, `0x4` Secondary serving |
| `varNearbyCells` | Array of nearby cell towers | variable name (bare word) — output (output) |
| `varCellRssis` | Array of signal strengths (dBm) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: cell_site_near
  block: CellSiteNear
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  matchCells:  # Cell towers — text, number or '=expr'
  subscriptionId:  # Subscription id — text, number or '=expr'
  connectionStatus:  # Connection status (Android 9+) — 0x1=None, 0x2=Primary serving, 0x4=Secondary serving
  varNearbyCells:  # Array of nearby cell towers — variable name (bare word) — output
  varCellRssis:  # Array of signal strengths (dBm) — variable name (bare word) — output
```

### CellSitePick

**Cell tower pick?** — Let user pick nearby cell towers.  
Group: Telephony · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/cell_site_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `initialCells` | Initial cell towers | text, number or '=expr' |
| `subscriptionId` | Subscription id | text, number or '=expr' |
| `varPickedCells` | Array of picked cell towers | variable name (bare word) — output (output) |

#### Template

```yaml
- id: cell_site_pick
  block: CellSitePick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  initialCells:  # Initial cell towers — text, number or '=expr'
  subscriptionId:  # Subscription id — text, number or '=expr'
  varPickedCells:  # Array of picked cell towers — variable name (bare word) — output
```

### DialNumber

**Dial number** — Dial a phone number, user must initiate call.  
Group: Telephony · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/dial_number.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `phoneNumber` | Phone number | text, number or '=expr' |
| `subscriptionId` | Subscription id | text, number or '=expr' |
| `simSlotIndex` | SIM slot | text, number or '=expr' |

#### Template

```yaml
- id: dial_number
  block: DialNumber
  onComplete: <next block id>  # OK — next block after this action
  phoneNumber:  # Phone number — text, number or '=expr'
  subscriptionId:  # Subscription id — text, number or '=expr'
  simSlotIndex:  # SIM slot — text, number or '=expr'
```

### DtmfTonePlay

**DTMF tone play** — Play a DTMF tone in an ongoing call.  
Group: Telephony · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/dtmf_tone_play.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When completed; app default `0` |
| `tone` | Tone | one of: `0` DTMF key 0, `1` DTMF key 1, `2` DTMF key 2, `3` DTMF key 3, `4` DTMF key 4, `5` DTMF key 5, `6` DTMF key 6, `7` DTMF key 7, `8` DTMF key 8, `9` DTMF key 9, `11` DTMF key #, `10` DTMF key * |
| `duration` | Duration | number of seconds or '=expr' |

#### Template

```yaml
- id: dtmf_tone_play
  block: DtmfTonePlay
  onComplete: <next block id>  # OK — next block after this action
  continuity: 0  # Proceed — 0=Immediately, 1=When completed
  tone:  # Tone — 0=DTMF key 0, 1=DTMF key 1, 2=DTMF key 2, 3=DTMF key 3, 4=DTMF key 4, 5=DTMF key 5, …
  duration:  # Duration — number of seconds or '=expr'
```

### DtmfToneStop

**DTMF tone stop** — Stop any DTMF tone playback.  
Group: Telephony · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/dtmf_tone_stop.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |

#### Template

```yaml
- id: dtmf_tone_stop
  block: DtmfToneStop
  onComplete: <next block id>  # OK — next block after this action
```

### MobileNetworkPreferred

**Mobile network preferred?** — Check the preferred mobile network type (G2/G3/G4/G5).  
Group: Telephony · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/mobile_network_preferred.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `networkType` | Mobile network | one of: `0x2` 2G, `0x4` 3G, `0x8` 4G, `0x10` 5G |
| `subscriptionId` | Subscription id | text, number or '=expr' |
| `varCurrentNetworkType` | Current mobile network | variable name (bare word) — output (output) |

#### Template

```yaml
- id: mobile_network_preferred
  block: MobileNetworkPreferred
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  networkType:  # Mobile network — 0x2=2G, 0x4=3G, 0x8=4G, 0x10=5G
  subscriptionId:  # Subscription id — text, number or '=expr'
  varCurrentNetworkType:  # Current mobile network — variable name (bare word) — output
```

### MobileNetworkPreferredSet

**Mobile network preferred set** — Set preferred mobile network type (G2/G3/G4/G5).  
Group: Telephony · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/mobile_network_preferred_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `networkType` | Mobile network | one of: `0` System default, `0x2` 2G, `0x4` 3G, `0x8` 4G, `0x10` 5G, `6` 2G/3G, `14` 2G/3G/4G, `12` 3G/4G, `30` 2G/3G/4G/5G, `28` 3G/4G/5G, `24` 4G/5G |
| `subscriptionId` | Subscription id | text, number or '=expr' |

#### Template

```yaml
- id: mobile_network_preferred_set
  block: MobileNetworkPreferredSet
  onComplete: <next block id>  # OK — next block after this action
  networkType:  # Mobile network — 0=System default, 0x2=2G, 0x4=3G, 0x8=4G, 0x10=5G, 6=2G/3G, …
  subscriptionId:  # Subscription id — text, number or '=expr'
```

### MobileOperator

**Mobile operator?** — Check the mobile operator.  
Group: Telephony · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/mobile_operator.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `operatorName` | Operator name | text, number or '=expr' |
| `operatorCode` | Operator code | text, number or '=expr' |
| `subscriptionId` | Subscription id | text, number or '=expr' |
| `varCurrentOperatorName` | Current operator name | variable name (bare word) — output (output) |
| `varCurrentOperatorCode` | Current operator code | variable name (bare word) — output (output) |
| `varCurrentCountryCode` | Current operator country code | variable name (bare word) — output (output) |

#### Template

```yaml
- id: mobile_operator
  block: MobileOperator
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  operatorName:  # Operator name — text, number or '=expr'
  operatorCode:  # Operator code — text, number or '=expr'
  subscriptionId:  # Subscription id — text, number or '=expr'
  varCurrentOperatorName:  # Current operator name — variable name (bare word) — output
  varCurrentOperatorCode:  # Current operator code — variable name (bare word) — output
  varCurrentCountryCode:  # Current operator country code — variable name (bare word) — output
```

### MobileServiceState

**Mobile service state?** — Check the mobile service state.  
Group: Telephony · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/mobile_service_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `serviceStates` | Mobile service states | one of: `0x1` In service, `0x2` Out of service, `0x4` Emergency only, `0x8` Power off |
| `subscriptionId` | Subscription id | text, number or '=expr' |
| `varCurrentServiceState` | Current mobile service state | variable name (bare word) — output (output) |

#### Template

```yaml
- id: mobile_service_state
  block: MobileServiceState
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  serviceStates:  # Mobile service states — 0x1=In service, 0x2=Out of service, 0x4=Emergency only, 0x8=Power off
  subscriptionId:  # Subscription id — text, number or '=expr'
  varCurrentServiceState:  # Current mobile service state — variable name (bare word) — output
```

### RingerSilence

**Ringer silence** — Silence the ringer and stop vibrate if a call is ringing.  
Group: Telephony · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/ringer_silence.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |

#### Template

```yaml
- id: ringer_silence
  block: RingerSilence
  onComplete: <next block id>  # OK — next block after this action
```

### Roaming

**Roaming?** — Check roaming status.  
Group: Telephony · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/roaming.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `subscriptionId` | Subscription id | text, number or '=expr' |

#### Template

```yaml
- id: roaming
  block: Roaming
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  subscriptionId:  # Subscription id — text, number or '=expr'
```

### SubscriptionDefaultGet

**Subscription default get** — Get default SIM card/subscription for a particular usage.  
Group: Telephony · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/subscription_default_get.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed (Android 8+); app default `1` |
| `usage` | Usage | one of: `0` Generic, `1` Voice, `2` Data, `3` SMS |
| `varSimSlotIndex` | SIM slot (Android 5.1+) | variable name (bare word) — output (output) |
| `varSubscriptionId` | Subscription id | variable name (bare word) — output (output) |

#### Template

```yaml
- id: subscription_default_get
  block: SubscriptionDefaultGet
  onComplete: <next block id>  # OK — next block after this action
  continuity: 1  # Proceed — 0=Immediately, 1=When changed (Android 8+)
  usage:  # Usage — 0=Generic, 1=Voice, 2=Data, 3=SMS
  varSimSlotIndex:  # SIM slot (Android 5.1+) — variable name (bare word) — output
  varSubscriptionId:  # Subscription id — variable name (bare word) — output
```

### SubscriptionDefaultSet

**Subscription default set** — Set default SIM card/subscription for a particular usage.  
Group: Telephony · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/subscription_default_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `usage` | Usage | one of: `1` Voice, `2` Data, `3` SMS |
| `subscriptionId` | Subscription id | text, number or '=expr' |

#### Template

```yaml
- id: subscription_default_set
  block: SubscriptionDefaultSet
  onComplete: <next block id>  # OK — next block after this action
  usage:  # Usage — 1=Voice, 2=Data, 3=SMS
  subscriptionId:  # Subscription id — text, number or '=expr'
```

### SubscriptionPick

**Subscription pick?** — Let user pick a SIM card/subscription.  
Group: Telephony · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/subscription_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `varSimSlotIndex` | Picked SIM slot | variable name (bare word) — output (output) |
| `varSubscriptionId` | Picked subscription id | variable name (bare word) — output (output) |

#### Template

```yaml
- id: subscription_pick
  block: SubscriptionPick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  varSimSlotIndex:  # Picked SIM slot — variable name (bare word) — output
  varSubscriptionId:  # Picked subscription id — variable name (bare word) — output
```

### SubscriptionSetState

**Subscription set state** — Enable or disable a SIM/carrier subscription.  
Group: Telephony · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/subscription_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Subscription state | one of: `1` On, `0` Off |
| `subscriptionId` | Subscription id | text, number or '=expr' |

#### Template

```yaml
- id: subscription_set_state
  block: SubscriptionSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # Subscription state — 1=On, 0=Off
  subscriptionId:  # Subscription id — text, number or '=expr'
```

### UssdRequest

**USSD request** — Send a USSD request and await response.  
Group: Telephony · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/ussd_request.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `request` | USSD request | text, number or '=expr' |
| `subscriptionId` | Subscription id | text, number or '=expr' |
| `varResponse` | USSD response | variable name (bare word) — output (output) |

#### Template

```yaml
- id: ussd_request
  block: UssdRequest
  onComplete: <next block id>  # OK — next block after this action
  request:  # USSD request — text, number or '=expr'
  subscriptionId:  # Subscription id — text, number or '=expr'
  varResponse:  # USSD response — variable name (bare word) — output
```

## File & storage

### FileApkExtract

**File APK extract** — Extract content from an Android Package file.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/file_apk_extract.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `sourceFile` | File | file path text or '=expr' |
| `varManifest` | AndroidManifest XML text | variable name (bare word) — output (output) |

#### Template

```yaml
- id: file_apk_extract
  block: FileApkExtract
  onComplete: <next block id>  # OK — next block after this action
  sourceFile:  # File — file path text or '=expr'
  varManifest:  # AndroidManifest XML text — variable name (bare word) — output
```

### FileCopy

**File copy** — Copy content on external storage.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/file_copy.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `sourcePath` | Source path | file path text or '=expr' |
| `targetPath` | Destination path | file path text or '=expr' |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |
| `onlyNewerFiles` | Update | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: file_copy
  block: FileCopy
  onComplete: <next block id>  # OK — next block after this action
  sourcePath:  # Source path — file path text or '=expr'
  targetPath:  # Destination path — file path text or '=expr'
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
  onlyNewerFiles:  # Update — true/false (stored as 1/0) or '=expr'
```

### FileDelete

**File delete** — Delete content on external storage.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/file_delete.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `path` | Path | file path text or '=expr' |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: file_delete
  block: FileDelete
  onComplete: <next block id>  # OK — next block after this action
  path:  # Path — file path text or '=expr'
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
```

### FileExists

**File exists?** — Check if a file or directory exists on external storage, and get information about it.  
Group: File & storage · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/file_exists.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `path` | Path | file path text or '=expr' |
| `varType` | Type | variable name (bare word) — output (output) |
| `varSize` | Size (B) | variable name (bare word) — output (output) |
| `varLastModified` | Last modified (timestamp) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: file_exists
  block: FileExists
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  path:  # Path — file path text or '=expr'
  varType:  # Type — variable name (bare word) — output
  varSize:  # Size (B) — variable name (bare word) — output
  varLastModified:  # Last modified (timestamp) — variable name (bare word) — output
```

### FileList

**File list** — List content on external storage.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/file_list.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `path` | Path | file path text or '=expr' |
| `types` | Types | one of: `1` File, `2` Directory |
| `modifiedSince` | Modified since | time in seconds since epoch ('=Now', '=date(...)')  |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |
| `varFiles` | Array of filenames | variable name (bare word) — output (output) |

#### Template

```yaml
- id: file_list
  block: FileList
  onComplete: <next block id>  # OK — next block after this action
  path:  # Path — file path text or '=expr'
  types:  # Types — 1=File, 2=Directory
  modifiedSince:  # Modified since — time in seconds since epoch ('=Now', '=date(...)') 
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
  varFiles:  # Array of filenames — variable name (bare word) — output
```

### FileMakeDirectory

**File make directory** — Create a directory on external storage.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/file_make_directory.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `path` | Path | file path text or '=expr' |

#### Template

```yaml
- id: file_make_directory
  block: FileMakeDirectory
  onComplete: <next block id>  # OK — next block after this action
  path:  # Path — file path text or '=expr'
```

### FileMonitor

**File monitor** — Await file system alterations.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/file_monitor.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `path` | Path | file path text or '=expr' |
| `events` | Events | one of: `1` File accessed, `2` File modified, `4` Attribute changed, `8` Writable file closed, `16` Read-only file closed, `32` File opened, `64` File moved from, `128` File moved to, `256` File created, `512` File deleted, `1024` Self deleted, `2048` Self moved |
| `varAlterationPath` | Path of alteration | variable name (bare word) — output (output) |
| `varAlterationEvent` | Alteration event | variable name (bare word) — output (output) |

#### Template

```yaml
- id: file_monitor
  block: FileMonitor
  onComplete: <next block id>  # OK — next block after this action
  path:  # Path — file path text or '=expr'
  events:  # Events — 1=File accessed, 2=File modified, 4=Attribute changed, 8=Writable file closed, 16=Read-only file closed, 32=File opened, …
  varAlterationPath:  # Path of alteration — variable name (bare word) — output
  varAlterationEvent:  # Alteration event — variable name (bare word) — output
```

### FileMove

**File move** — Move file or directory on external storage.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/file_move.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `sourcePath` | Source path | file path text or '=expr' |
| `targetPath` | Destination path | file path text or '=expr' |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: file_move
  block: FileMove
  onComplete: <next block id>  # OK — next block after this action
  sourcePath:  # Source path — file path text or '=expr'
  targetPath:  # Destination path — file path text or '=expr'
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
```

### FileMultipartExtract

**File multipart extract** — Extract a single part of an multipart encoded file.  
Group: File & storage · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/file_multipart_extract.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `sourceFile` | File | file path text or '=expr' |
| `boundaryMark` | Boundary mark | text, number or '=expr' |
| `partName` | Part name | text, number or '=expr' |
| `partIndex` | Part index | text, number or '=expr' |
| `saveBody` | Save part | one of: `0` Don’t save, `1` Save to variable as text, `2` Save to file |
| `bodyPath` | Part path | file path text or '=expr' |
| `varPartBody` | Part content or filename | variable name (bare word) — output (output) |
| `varPartHeaders` | Part headers dictionary | variable name (bare word) — output (output) |

#### Template

```yaml
- id: file_multipart_extract
  block: FileMultipartExtract
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  sourceFile:  # File — file path text or '=expr'
  boundaryMark:  # Boundary mark — text, number or '=expr'
  partName:  # Part name — text, number or '=expr'
  partIndex:  # Part index — text, number or '=expr'
  saveBody:  # Save part — 0=Don’t save, 1=Save to variable as text, 2=Save to file
  bodyPath:  # Part path — file path text or '=expr'
  varPartBody:  # Part content or filename — variable name (bare word) — output
  varPartHeaders:  # Part headers dictionary — variable name (bare word) — output
```

### FilePick

**File pick?** — Let user pick a file or directory on external storage.  
Group: File & storage · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/file_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `types` | Types | one of: `1` File, `2` Directory |
| `writable` | Writable | true/false (stored as 1/0) or '=expr' |
| `allowNew` | Allow new | true/false (stored as 1/0) or '=expr' |
| `fileExtension` | File extension | text, number or '=expr' |
| `initialPath` | Initial path | file path text or '=expr' |
| `varPickedPath` | Picked path | variable name (bare word) — output (output) |

#### Template

```yaml
- id: file_pick
  block: FilePick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  types:  # Types — 1=File, 2=Directory
  writable:  # Writable — true/false (stored as 1/0) or '=expr'
  allowNew:  # Allow new — true/false (stored as 1/0) or '=expr'
  fileExtension:  # File extension — text, number or '=expr'
  initialPath:  # Initial path — file path text or '=expr'
  varPickedPath:  # Picked path — variable name (bare word) — output
```

### FileRead

**File read text** — Read content of text file.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/file_read.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `sourceFile` | File | file path text or '=expr' |
| `charset` | Charset | one of the choices (value or title) or '=expr' |
| `varContent` | Text content | variable name (bare word) — output (output) |

#### Template

```yaml
- id: file_read
  block: FileRead
  onComplete: <next block id>  # OK — next block after this action
  sourceFile:  # File — file path text or '=expr'
  charset:  # Charset — one of the choices (value or title) or '=expr'
  varContent:  # Text content — variable name (bare word) — output
```

### FileWrite

**File write** — Write content to file.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/file_write.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `targetFile` | File | file path text or '=expr' |
| `charset` | Charset | one of the choices (value or title) or '=expr' |
| `decode` | Decode | one of: `base64` Base64, `hex` Hex |
| `append` | Append | true/false (stored as 1/0) or '=expr' |
| `content` | Content | text, number or '=expr' |

#### Template

```yaml
- id: file_write
  block: FileWrite
  onComplete: <next block id>  # OK — next block after this action
  targetFile:  # File — file path text or '=expr'
  charset:  # Charset — one of the choices (value or title) or '=expr'
  decode:  # Decode — base64=Base64, hex=Hex
  append:  # Append — true/false (stored as 1/0) or '=expr'
  content:  # Content — text, number or '=expr'
```

### FtpDelete

**FTP delete** — Delete content on a FTP server.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/ftp_delete.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `host` | Hostname or IP address | text, number or '=expr' |
| `port` | Port | text, number or '=expr' |
| `security` | Connection security | true/false (stored as 1/0) or '=expr' |
| `trust` | Certificate | true/false (stored as 1/0) or '=expr' |
| `prot` | Data channel protection | one of: `C` Clear, `S` Safe, `E` Confidential, `P` Private |
| `account` | Log in account | text, number or '=expr' |
| `charset` | Control encoding | one of the choices (value or title) or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: ftp_delete
  block: FtpDelete
  onComplete: <next block id>  # OK — next block after this action
  host:  # Hostname or IP address — text, number or '=expr'
  port:  # Port — text, number or '=expr'
  security:  # Connection security — true/false (stored as 1/0) or '=expr'
  trust:  # Certificate — true/false (stored as 1/0) or '=expr'
  prot:  # Data channel protection — C=Clear, S=Safe, E=Confidential, P=Private
  account:  # Log in account — text, number or '=expr'
  charset:  # Control encoding — one of the choices (value or title) or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
```

### FtpDownload

**FTP download** — Download content from a FTP server.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/ftp_download.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `host` | Hostname or IP address | text, number or '=expr' |
| `port` | Port | text, number or '=expr' |
| `security` | Connection security | true/false (stored as 1/0) or '=expr' |
| `trust` | Certificate | true/false (stored as 1/0) or '=expr' |
| `prot` | Data channel protection | one of: `C` Clear, `S` Safe, `E` Confidential, `P` Private |
| `account` | Log in account | text, number or '=expr' |
| `charset` | Control encoding | one of the choices (value or title) or '=expr' |
| `localPath` | Local path | file path text or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: ftp_download
  block: FtpDownload
  onComplete: <next block id>  # OK — next block after this action
  host:  # Hostname or IP address — text, number or '=expr'
  port:  # Port — text, number or '=expr'
  security:  # Connection security — true/false (stored as 1/0) or '=expr'
  trust:  # Certificate — true/false (stored as 1/0) or '=expr'
  prot:  # Data channel protection — C=Clear, S=Safe, E=Confidential, P=Private
  account:  # Log in account — text, number or '=expr'
  charset:  # Control encoding — one of the choices (value or title) or '=expr'
  localPath:  # Local path — file path text or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
```

### FtpList

**FTP list** — List content on a FTP server.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/ftp_list.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `host` | Hostname or IP address | text, number or '=expr' |
| `port` | Port | text, number or '=expr' |
| `security` | Connection security | true/false (stored as 1/0) or '=expr' |
| `trust` | Certificate | true/false (stored as 1/0) or '=expr' |
| `prot` | Data channel protection | one of: `C` Clear, `S` Safe, `E` Confidential, `P` Private |
| `account` | Log in account | text, number or '=expr' |
| `charset` | Control encoding | one of the choices (value or title) or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |
| `types` | Content type | one of: `1` File, `2` Directory |
| `modifiedSince` | Modified since | time in seconds since epoch ('=Now', '=date(...)')  |
| `varFiles` | Array of filenames | variable name (bare word) — output (output) |

#### Template

```yaml
- id: ftp_list
  block: FtpList
  onComplete: <next block id>  # OK — next block after this action
  host:  # Hostname or IP address — text, number or '=expr'
  port:  # Port — text, number or '=expr'
  security:  # Connection security — true/false (stored as 1/0) or '=expr'
  trust:  # Certificate — true/false (stored as 1/0) or '=expr'
  prot:  # Data channel protection — C=Clear, S=Safe, E=Confidential, P=Private
  account:  # Log in account — text, number or '=expr'
  charset:  # Control encoding — one of the choices (value or title) or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
  types:  # Content type — 1=File, 2=Directory
  modifiedSince:  # Modified since — time in seconds since epoch ('=Now', '=date(...)') 
  varFiles:  # Array of filenames — variable name (bare word) — output
```

### FtpMakeDirectory

**FTP make directory** — Create a directory on a FTP server.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/ftp_make_directory.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `host` | Hostname or IP address | text, number or '=expr' |
| `port` | Port | text, number or '=expr' |
| `security` | Connection security | true/false (stored as 1/0) or '=expr' |
| `trust` | Certificate | true/false (stored as 1/0) or '=expr' |
| `prot` | Data channel protection | one of: `C` Clear, `S` Safe, `E` Confidential, `P` Private |
| `account` | Log in account | text, number or '=expr' |
| `charset` | Control encoding | one of the choices (value or title) or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |

#### Template

```yaml
- id: ftp_make_directory
  block: FtpMakeDirectory
  onComplete: <next block id>  # OK — next block after this action
  host:  # Hostname or IP address — text, number or '=expr'
  port:  # Port — text, number or '=expr'
  security:  # Connection security — true/false (stored as 1/0) or '=expr'
  trust:  # Certificate — true/false (stored as 1/0) or '=expr'
  prot:  # Data channel protection — C=Clear, S=Safe, E=Confidential, P=Private
  account:  # Log in account — text, number or '=expr'
  charset:  # Control encoding — one of the choices (value or title) or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
```

### FtpUpload

**FTP upload** — Upload content to a FTP server.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/ftp_upload.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `host` | Hostname or IP address | text, number or '=expr' |
| `port` | Port | text, number or '=expr' |
| `security` | Connection security | true/false (stored as 1/0) or '=expr' |
| `trust` | Certificate | true/false (stored as 1/0) or '=expr' |
| `prot` | Data channel protection | one of: `C` Clear, `S` Safe, `E` Confidential, `P` Private |
| `account` | Log in account | text, number or '=expr' |
| `charset` | Control encoding | one of the choices (value or title) or '=expr' |
| `localPath` | Local path | file path text or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: ftp_upload
  block: FtpUpload
  onComplete: <next block id>  # OK — next block after this action
  host:  # Hostname or IP address — text, number or '=expr'
  port:  # Port — text, number or '=expr'
  security:  # Connection security — true/false (stored as 1/0) or '=expr'
  trust:  # Certificate — true/false (stored as 1/0) or '=expr'
  prot:  # Data channel protection — C=Clear, S=Safe, E=Confidential, P=Private
  account:  # Log in account — text, number or '=expr'
  charset:  # Control encoding — one of the choices (value or title) or '=expr'
  localPath:  # Local path — file path text or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
```

### GDriveDelete

**Google Drive delete** — Delete content on Google Drive.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/gdrive_delete.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `account` | Google account | text, number or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |
| `trash` | Trash | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: g_drive_delete
  block: GDriveDelete
  onComplete: <next block id>  # OK — next block after this action
  account:  # Google account — text, number or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
  trash:  # Trash — true/false (stored as 1/0) or '=expr'
```

### GDriveDownload

**Google Drive download** — Download content from Google Drive.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/gdrive_download.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `account` | Google account | text, number or '=expr' |
| `localPath` | Local path | file path text or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |
| `onlyNewerFiles` | Update | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: g_drive_download
  block: GDriveDownload
  onComplete: <next block id>  # OK — next block after this action
  account:  # Google account — text, number or '=expr'
  localPath:  # Local path — file path text or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
  onlyNewerFiles:  # Update — true/false (stored as 1/0) or '=expr'
```

### GDriveFileExists

**Google Drive file exists?** — Check if a file or directory exists on Google Drive, and get information about it.  
Group: File & storage · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/gdrive_file_exists.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `account` | Google account | text, number or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |
| `varType` | Type | variable name (bare word) — output (output) |
| `varSize` | Size (B) | variable name (bare word) — output (output) |
| `varLastModified` | Last modified (timestamp) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: g_drive_file_exists
  block: GDriveFileExists
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  account:  # Google account — text, number or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
  varType:  # Type — variable name (bare word) — output
  varSize:  # Size (B) — variable name (bare word) — output
  varLastModified:  # Last modified (timestamp) — variable name (bare word) — output
```

### GDriveList

**Google Drive list** — List content on Google Drive.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/gdrive_list.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `account` | Google account | text, number or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |
| `types` | Content type | one of: `1` File, `2` Directory |
| `modifiedSince` | Modified since | time in seconds since epoch ('=Now', '=date(...)')  |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |
| `varFiles` | Array of filenames | variable name (bare word) — output (output) |

#### Template

```yaml
- id: g_drive_list
  block: GDriveList
  onComplete: <next block id>  # OK — next block after this action
  account:  # Google account — text, number or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
  types:  # Content type — 1=File, 2=Directory
  modifiedSince:  # Modified since — time in seconds since epoch ('=Now', '=date(...)') 
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
  varFiles:  # Array of filenames — variable name (bare word) — output
```

### GDriveMakeDirectory

**Google Drive make directory** — Create a directory on Google Drive.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/gdrive_make_directory.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `account` | Google account | text, number or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |

#### Template

```yaml
- id: g_drive_make_directory
  block: GDriveMakeDirectory
  onComplete: <next block id>  # OK — next block after this action
  account:  # Google account — text, number or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
```

### GDriveShare

**Google Drive share** — Share content on Google Drive.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/gdrive_share.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `account` | Google account | text, number or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |
| `varDownloadUrl` | Download URL | variable name (bare word) — output (output) |

#### Template

```yaml
- id: g_drive_share
  block: GDriveShare
  onComplete: <next block id>  # OK — next block after this action
  account:  # Google account — text, number or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
  varDownloadUrl:  # Download URL — variable name (bare word) — output
```

### GDriveUpload

**Google Drive upload** — Upload content to Google Drive.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/gdrive_upload.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `account` | Google account | text, number or '=expr' |
| `localPath` | Local path | file path text or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |
| `onlyNewerFiles` | Update | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: g_drive_upload
  block: GDriveUpload
  onComplete: <next block id>  # OK — next block after this action
  account:  # Google account — text, number or '=expr'
  localPath:  # Local path — file path text or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
  onlyNewerFiles:  # Update — true/false (stored as 1/0) or '=expr'
```

### OneDriveDelete

**OneDrive delete** — Delete content on Microsoft OneDrive.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/onedrive_delete.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `account` | Microsoft account | text, number or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |
| `trash` | Trash | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: one_drive_delete
  block: OneDriveDelete
  onComplete: <next block id>  # OK — next block after this action
  account:  # Microsoft account — text, number or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
  trash:  # Trash — true/false (stored as 1/0) or '=expr'
```

### OneDriveDownload

**OneDrive download** — Download content from Microsoft OneDrive.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/onedrive_download.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `account` | Microsoft account | text, number or '=expr' |
| `localPath` | Local path | file path text or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |
| `onlyNewerFiles` | Update | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: one_drive_download
  block: OneDriveDownload
  onComplete: <next block id>  # OK — next block after this action
  account:  # Microsoft account — text, number or '=expr'
  localPath:  # Local path — file path text or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
  onlyNewerFiles:  # Update — true/false (stored as 1/0) or '=expr'
```

### OneDriveFileExists

**OneDrive file exists?** — Check if a file or directory exists on Microsoft OneDrive, and get information about it.  
Group: File & storage · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/onedrive_file_exists.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `account` | Microsoft account | text, number or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |
| `varType` | Type | variable name (bare word) — output (output) |
| `varSize` | Size (B) | variable name (bare word) — output (output) |
| `varLastModified` | Last modified (timestamp) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: one_drive_file_exists
  block: OneDriveFileExists
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  account:  # Microsoft account — text, number or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
  varType:  # Type — variable name (bare word) — output
  varSize:  # Size (B) — variable name (bare word) — output
  varLastModified:  # Last modified (timestamp) — variable name (bare word) — output
```

### OneDriveList

**OneDrive list** — List content on Microsoft OneDrive.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/onedrive_list.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `account` | Microsoft account | text, number or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |
| `types` | Content type | one of: `1` File, `2` Directory |
| `modifiedSince` | Modified since | time in seconds since epoch ('=Now', '=date(...)')  |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |
| `varFiles` | Array of filenames | variable name (bare word) — output (output) |

#### Template

```yaml
- id: one_drive_list
  block: OneDriveList
  onComplete: <next block id>  # OK — next block after this action
  account:  # Microsoft account — text, number or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
  types:  # Content type — 1=File, 2=Directory
  modifiedSince:  # Modified since — time in seconds since epoch ('=Now', '=date(...)') 
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
  varFiles:  # Array of filenames — variable name (bare word) — output
```

### OneDriveMakeDirectory

**OneDrive make directory** — Create a directory on Microsoft OneDrive.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/onedrive_make_directory.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `account` | Microsoft account | text, number or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |

#### Template

```yaml
- id: one_drive_make_directory
  block: OneDriveMakeDirectory
  onComplete: <next block id>  # OK — next block after this action
  account:  # Microsoft account — text, number or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
```

### OneDriveUpload

**OneDrive upload** — Upload content to Microsoft OneDrive.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/onedrive_upload.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `account` | Microsoft account | text, number or '=expr' |
| `localPath` | Local path | file path text or '=expr' |
| `remotePath` | Remote path | text, number or '=expr' |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |
| `onlyNewerFiles` | Update | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: one_drive_upload
  block: OneDriveUpload
  onComplete: <next block id>  # OK — next block after this action
  account:  # Microsoft account — text, number or '=expr'
  localPath:  # Local path — file path text or '=expr'
  remotePath:  # Remote path — text, number or '=expr'
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
  onlyNewerFiles:  # Update — true/false (stored as 1/0) or '=expr'
```

### StorageMediaMounted

**Storage media mounted?** — Check if external storage media is mounted or unmounted.  
Group: File & storage · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/storage_media_mounted.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `path` | Mounting point path | file path text or '=expr' |
| `writable` | State | true/false (stored as 1/0) or '=expr' |
| `varMountPath` | Mounting point path | variable name (bare word) — output (output) |

#### Template

```yaml
- id: storage_media_mounted
  block: StorageMediaMounted
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  path:  # Mounting point path — file path text or '=expr'
  writable:  # State — true/false (stored as 1/0) or '=expr'
  varMountPath:  # Mounting point path — variable name (bare word) — output
```

### StorageSpace

**Storage space?** — Device storage space okay or low.  
Group: File & storage · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/storage_space.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `varUsableSpace` | Usable space (bytes) | variable name (bare word) |

#### Template

```yaml
- id: storage_space
  block: StorageSpace
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  varUsableSpace:  # Usable space (bytes) — variable name (bare word)
```

### StorageVolumeList

**Storage media list** — List mounted storage media.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/storage_volume_list.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `writable` | Writable | true/false (stored as 1/0) or '=expr' |
| `varMountPaths` | Array of mounting point path | variable name (bare word) — output (output) |

#### Template

```yaml
- id: storage_volume_list
  block: StorageVolumeList
  onComplete: <next block id>  # OK — next block after this action
  writable:  # Writable — true/false (stored as 1/0) or '=expr'
  varMountPaths:  # Array of mounting point path — variable name (bare word) — output
```

### ZipCompress

**Zip compress** — Create or update a zip file.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/zip_compress.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `zipFile` | Destination zip file | file path text or '=expr' |
| `sourcePath` | Source path | file path text or '=expr' |
| `targetPath` | Destination directory in zip | text, number or '=expr' |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |
| `update` | Update | true/false (stored as 1/0) or '=expr' |
| `compressionMethod` | Compression method | one of: `0` Stored, `1` Deflated fastest, `3` Deflated fast, `6` Deflated normal, `9` Deflated best |

#### Template

```yaml
- id: zip_compress
  block: ZipCompress
  onComplete: <next block id>  # OK — next block after this action
  zipFile:  # Destination zip file — file path text or '=expr'
  sourcePath:  # Source path — file path text or '=expr'
  targetPath:  # Destination directory in zip — text, number or '=expr'
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
  update:  # Update — true/false (stored as 1/0) or '=expr'
  compressionMethod:  # Compression method — 0=Stored, 1=Deflated fastest, 3=Deflated fast, 6=Deflated normal, 9=Deflated best
```

### ZipExtract

**Zip extract** — Extract content from a zip file.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/zip_extract.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `zipFile` | Source zip file | file path text or '=expr' |
| `targetPath` | Destination path | file path text or '=expr' |
| `sourcePath` | Source path in zip | text, number or '=expr' |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: zip_extract
  block: ZipExtract
  onComplete: <next block id>  # OK — next block after this action
  zipFile:  # Source zip file — file path text or '=expr'
  targetPath:  # Destination path — file path text or '=expr'
  sourcePath:  # Source path in zip — text, number or '=expr'
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
```

### ZipList

**Zip list** — List content of a zip file.  
Group: File & storage · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/zip_list.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `zipFile` | Source zip file | file path text or '=expr' |
| `sourcePath` | Source path in zip | text, number or '=expr' |
| `types` | Types | one of: `1` File, `2` Directory |
| `modifiedSince` | Modified since | time in seconds since epoch ('=Now', '=date(...)')  |
| `recursive` | Recursive | true/false (stored as 1/0) or '=expr' |
| `varFiles` | Array of filenames | variable name (bare word) — output (output) |

#### Template

```yaml
- id: zip_list
  block: ZipList
  onComplete: <next block id>  # OK — next block after this action
  zipFile:  # Source zip file — file path text or '=expr'
  sourcePath:  # Source path in zip — text, number or '=expr'
  types:  # Types — 1=File, 2=Directory
  modifiedSince:  # Modified since — time in seconds since epoch ('=Now', '=date(...)') 
  recursive:  # Recursive — true/false (stored as 1/0) or '=expr'
  varFiles:  # Array of filenames — variable name (bare word) — output
```

## Content

### AccountGenericAdd

**Account generic add** — Add or replace a “Generic credentials” account.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/account_generic_add.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `accountName` | Account name | text, number or '=expr' |
| `username` | Username | text, number or '=expr' |
| `password` | Password | text, number or '=expr' |

#### Template

```yaml
- id: account_generic_add
  block: AccountGenericAdd
  onComplete: <next block id>  # OK — next block after this action
  accountName:  # Account name — text, number or '=expr'
  username:  # Username — text, number or '=expr'
  password:  # Password — text, number or '=expr'
```

### AccountPick

**Account pick?** — Let user pick an account.  
Group: Content · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/account_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `accountType` | Account type | one of the choices (value or title) or '=expr' |
| `varPickedAccountName` | Account name | variable name (bare word) — output (output) |
| `varPickedAccountType` | Account type | variable name (bare word) — output (output) |

#### Template

```yaml
- id: account_pick
  block: AccountPick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  accountType:  # Account type — one of the choices (value or title) or '=expr'
  varPickedAccountName:  # Account name — variable name (bare word) — output
  varPickedAccountType:  # Account type — variable name (bare word) — output
```

### AccountSyncEnabled

**Account sync enabled?** — Check if automatic account data sync is enabled.  
Group: Content · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/account_sync_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `accountName` | Account name | text, number or '=expr' |
| `accountType` | Account type | text, number or '=expr' |
| `authority` | Data authority | text, number or '=expr' |

#### Template

```yaml
- id: account_sync_enabled
  block: AccountSyncEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  accountName:  # Account name — text, number or '=expr'
  accountType:  # Account type — text, number or '=expr'
  authority:  # Data authority — text, number or '=expr'
```

### AccountSyncRequest

**Account sync request** — Perform a manual account data sync.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/account_sync_request.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `accountName` | Account name | text, number or '=expr' |
| `accountType` | Account type | text, number or '=expr' |
| `authority` | Data authority | text, number or '=expr' |

#### Template

```yaml
- id: account_sync_request
  block: AccountSyncRequest
  onComplete: <next block id>  # OK — next block after this action
  accountName:  # Account name — text, number or '=expr'
  accountType:  # Account type — text, number or '=expr'
  authority:  # Data authority — text, number or '=expr'
```

### AccountSyncSetState

**Account sync set state** — Enable or disable the automatic account data sync.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/account_sync_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Auto-sync | one of: `1` On, `0` Off; app default `1` |
| `accountName` | Account name | text, number or '=expr' |
| `accountType` | Account type | text, number or '=expr' |
| `authority` | Data authority | text, number or '=expr' |

#### Template

```yaml
- id: account_sync_set_state
  block: AccountSyncSetState
  onComplete: <next block id>  # OK — next block after this action
  state: 1  # Auto-sync — 1=On, 0=Off
  accountName:  # Account name — text, number or '=expr'
  accountType:  # Account type — text, number or '=expr'
  authority:  # Data authority — text, number or '=expr'
```

### Alarm

**Alarm?** — Get or await an alarm set in the Clock app.  
Group: Content · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/alarm.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed, `2` When triggered; app default `1` |
| `varAlarmTimestamp` | Alarm timestamp | variable name (bare word) — output (output) |

#### Template

```yaml
- id: alarm
  block: Alarm
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed, 2=When triggered
  varAlarmTimestamp:  # Alarm timestamp — variable name (bare word) — output
```

### AlarmAdd

**Alarm add** — Set an alarm in the Clock app.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/alarm_add.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `timeOfDay` | Time of day | seconds since midnight or '=expr' |
| `weekdays` | Repeat weekdays (Android 4.4+) | one of: `0x1` Sunday, `0x2` Monday, `0x4` Tuesday, `0x8` Wednesday, `0x10` Thursday, `0x20` Friday, `0x40` Saturday |
| `label` | Label | text, number or '=expr' |
| `soundUri` | Sound URI (Android 4.4+) | text, number or '=expr' |
| `vibrate` | Vibrate (Android 4.4+) | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: alarm_add
  block: AlarmAdd
  onComplete: <next block id>  # OK — next block after this action
  timeOfDay:  # Time of day — seconds since midnight or '=expr'
  weekdays:  # Repeat weekdays (Android 4.4+) — 0x1=Sunday, 0x2=Monday, 0x4=Tuesday, 0x8=Wednesday, 0x10=Thursday, 0x20=Friday, …
  label:  # Label — text, number or '=expr'
  soundUri:  # Sound URI (Android 4.4+) — text, number or '=expr'
  vibrate:  # Vibrate (Android 4.4+) — true/false (stored as 1/0) or '=expr'
```

### CalendarEventAdd

**Calendar event add** — Add an event to a calendar.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/calendar_event_add.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `calendarUri` | Calendar URI | text, number or '=expr' |
| `beginTimestamp` | Begin timestamp | time in seconds since epoch ('=Now', '=date(...)')  |
| `endTimestamp` | End timestamp | time in seconds since epoch ('=Now', '=date(...)')  |
| `timeZone` | Time zone | one of the choices (value or title) or '=expr' |
| `title` | Title | text, number or '=expr' |
| `description` | Description | text, number or '=expr' |
| `locationName` | Location name | text, number or '=expr' |
| `attendees` | Attendees | text, number or '=expr' |
| `color` | Color | ARGB color number, e.g. 0xFF00FF00 as '=0xFF00FF00' |
| `availability` | Availability | one of: `0` Busy, `1` Free, `2` Tentative (Android 4.0.3+) |
| `accessLevel` | Privacy | one of: `0` Default, `1` Confidential, `2` Private, `3` Public |
| `reminderMethod` | Reminder method | one of: `0` Default, `1` Alert, `2` E-mail, `3` SMS, `4` Alarm |
| `reminderPeriod` | Reminder period | number of seconds or '=expr' |
| `varEventUri` | Created event URI | variable name (bare word) — output (output) |

#### Template

```yaml
- id: calendar_event_add
  block: CalendarEventAdd
  onComplete: <next block id>  # OK — next block after this action
  calendarUri:  # Calendar URI — text, number or '=expr'
  beginTimestamp:  # Begin timestamp — time in seconds since epoch ('=Now', '=date(...)') 
  endTimestamp:  # End timestamp — time in seconds since epoch ('=Now', '=date(...)') 
  timeZone:  # Time zone — one of the choices (value or title) or '=expr'
  title:  # Title — text, number or '=expr'
  description:  # Description — text, number or '=expr'
  locationName:  # Location name — text, number or '=expr'
  attendees:  # Attendees — text, number or '=expr'
  color:  # Color — ARGB color number, e.g. 0xFF00FF00 as '=0xFF00FF00'
  availability:  # Availability — 0=Busy, 1=Free, 2=Tentative (Android 4.0.3+)
  accessLevel:  # Privacy — 0=Default, 1=Confidential, 2=Private, 3=Public
  reminderMethod:  # Reminder method — 0=Default, 1=Alert, 2=E-mail, 3=SMS, 4=Alarm
  reminderPeriod:  # Reminder period — number of seconds or '=expr'
  varEventUri:  # Created event URI — variable name (bare word) — output
```

### CalendarEventGet

**Calendar event get** — Get a calendar event from a calendar.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/calendar_event_get.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `eventUri` | Event URI | text, number or '=expr' |
| `varCalendarUri` | Calendar URI | variable name (bare word) — output (output) |
| `varBeginTimestamp` | Begin timestamp | variable name (bare word) — output (output) |
| `varEndTimestamp` | End timestamp | variable name (bare word) — output (output) |
| `varAllDay` | All day | variable name (bare word) — output (output) |
| `varTimeZone` | Time zone | variable name (bare word) — output (output) |
| `varTitle` | Title | variable name (bare word) — output (output) |
| `varDescription` | Description | variable name (bare word) — output (output) |
| `varLocationName` | Location name | variable name (bare word) — output (output) |
| `varAttendees` | Array of attendees (email address) | variable name (bare word) — output (output) |
| `varColor` | Color | variable name (bare word) — output (output) |
| `varAvailability` | Availability | variable name (bare word) — output (output) |
| `varAccessLevel` | Privacy | variable name (bare word) — output (output) |

#### Template

```yaml
- id: calendar_event_get
  block: CalendarEventGet
  onComplete: <next block id>  # OK — next block after this action
  eventUri:  # Event URI — text, number or '=expr'
  varCalendarUri:  # Calendar URI — variable name (bare word) — output
  varBeginTimestamp:  # Begin timestamp — variable name (bare word) — output
  varEndTimestamp:  # End timestamp — variable name (bare word) — output
  varAllDay:  # All day — variable name (bare word) — output
  varTimeZone:  # Time zone — variable name (bare word) — output
  varTitle:  # Title — variable name (bare word) — output
  varDescription:  # Description — variable name (bare word) — output
  varLocationName:  # Location name — variable name (bare word) — output
  varAttendees:  # Array of attendees (email address) — variable name (bare word) — output
  varColor:  # Color — variable name (bare word) — output
  varAvailability:  # Availability — variable name (bare word) — output
  varAccessLevel:  # Privacy — variable name (bare word) — output
```

### CalendarEventQuery

**Calendar event query?** — Search for, or await calendar events.  
Group: Content · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/calendar_event_query.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When transition; app default `1` |
| `calendarUri` | Calendar URI | text, number or '=expr' |
| `minTimestamp` | Minimum timestamp | time in seconds since epoch ('=Now', '=date(...)')  |
| `maxTimestamp` | Maximum timestamp | time in seconds since epoch ('=Now', '=date(...)')  |
| `startOffset` | Start offset | number of seconds or '=expr' |
| `endOffset` | End offset | number of seconds or '=expr' |
| `title` | Title | text, number or '=expr' |
| `description` | Description | text, number or '=expr' |
| `locationName` | Location name | text, number or '=expr' |
| `attendees` | Attendees | text, number or '=expr' |
| `availability` | Availability | one of: `0x1` Busy, `0x2` Free, `0x4` Tentative (Android 4.0.3+) |
| `ignoreAllDay` | All day | true/false (stored as 1/0) or '=expr' |
| `varEventUris` | Array of event URIs | variable name (bare word) |

#### Template

```yaml
- id: calendar_event_query
  block: CalendarEventQuery
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When transition
  calendarUri:  # Calendar URI — text, number or '=expr'
  minTimestamp:  # Minimum timestamp — time in seconds since epoch ('=Now', '=date(...)') 
  maxTimestamp:  # Maximum timestamp — time in seconds since epoch ('=Now', '=date(...)') 
  startOffset:  # Start offset — number of seconds or '=expr'
  endOffset:  # End offset — number of seconds or '=expr'
  title:  # Title — text, number or '=expr'
  description:  # Description — text, number or '=expr'
  locationName:  # Location name — text, number or '=expr'
  attendees:  # Attendees — text, number or '=expr'
  availability:  # Availability — 0x1=Busy, 0x2=Free, 0x4=Tentative (Android 4.0.3+)
  ignoreAllDay:  # All day — true/false (stored as 1/0) or '=expr'
  varEventUris:  # Array of event URIs — variable name (bare word)
```

### CalendarPick

**Calendar pick?** — Let user pick a calendar.  
Group: Content · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/calendar_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `writable` | Writable | true/false (stored as 1/0) or '=expr' |
| `hidden` | Hidden | true/false (stored as 1/0) or '=expr' |
| `varCalendarUri` | Calendar URI | variable name (bare word) — output (output) |

#### Template

```yaml
- id: calendar_pick
  block: CalendarPick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  writable:  # Writable — true/false (stored as 1/0) or '=expr'
  hidden:  # Hidden — true/false (stored as 1/0) or '=expr'
  varCalendarUri:  # Calendar URI — variable name (bare word) — output
```

### ContactPick

**Contact pick?** — Let user pick a contact.  
Group: Content · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/contact_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `varContactUri` | Contact URI | variable name (bare word) — output (output) |

#### Template

```yaml
- id: contact_pick
  block: ContactPick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  varContactUri:  # Contact URI — variable name (bare word) — output
```

### ContactQuery

**Contact query?** — Search for a contact.  
Group: Content · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/contact_query.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `queryValue` | Query value | text, number or '=expr' |
| `valueType` | Value type | one of: `vnd.android.cursor.item/email_v2` E-mail, `vnd.android.cursor.item/contact` Contact URI, `vnd.android.cursor.item/contact_event` Event, `vnd.android.cursor.item/im` IM, `vnd.android.cursor.item/nickname` Nickname, `vnd.android.cursor.item/note` Note, `vnd.android.cursor.item/organization` Organization, `vnd.android.cursor.item/phone_v2` Phone number, `vnd.android.cursor.item/sip_address` SIP, `vnd.android.cursor.item/name` Display name, `vnd.android.cursor.item/postal-address_v2` Postal address, `vnd.android.cursor.item/website` Website |
| `varDisplayName` | Display name | variable name (bare word) — output (output) |
| `varNickname` | Nickname | variable name (bare word) — output (output) |
| `varCompany` | Company name | variable name (bare word) — output (output) |
| `varPhoneNumber` | Primary phone number | variable name (bare word) — output (output) |
| `varEmail` | Primary e-mail | variable name (bare word) — output (output) |
| `varPostalAddress` | Primary postal address | variable name (bare word) — output (output) |
| `varGroups` | Array of group titles | variable name (bare word) — output (output) |
| `varUri` | Contact URI | variable name (bare word) — output (output) |

#### Template

```yaml
- id: contact_query
  block: ContactQuery
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  queryValue:  # Query value — text, number or '=expr'
  valueType:  # Value type — vnd.android.cursor.item/email_v2=E-mail, vnd.android.cursor.item/contact=Contact URI, vnd.android.cursor.item/contact_event=Event, vnd.android.cursor.item/im=IM, vnd.android.cursor.item/nickname=Nickname, vnd.android.cursor.item/note=Note, …
  varDisplayName:  # Display name — variable name (bare word) — output
  varNickname:  # Nickname — variable name (bare word) — output
  varCompany:  # Company name — variable name (bare word) — output
  varPhoneNumber:  # Primary phone number — variable name (bare word) — output
  varEmail:  # Primary e-mail — variable name (bare word) — output
  varPostalAddress:  # Primary postal address — variable name (bare word) — output
  varGroups:  # Array of group titles — variable name (bare word) — output
  varUri:  # Contact URI — variable name (bare word) — output
```

### ContentChanged

**Content changed** — Await content change.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/content_changed.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `uri` | Content URI | text, number or '=expr' |
| `descendants` | Descendants | true/false (stored as 1/0) or '=expr' |
| `varChangeUri` | URI of content changed (Android 4.1+) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: content_changed
  block: ContentChanged
  onComplete: <next block id>  # OK — next block after this action
  uri:  # Content URI — text, number or '=expr'
  descendants:  # Descendants — true/false (stored as 1/0) or '=expr'
  varChangeUri:  # URI of content changed (Android 4.1+) — variable name (bare word) — output
```

### ContentDelete

**Content delete** — Delete from a content provider.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/content_delete.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `uri` | Content URI | text, number or '=expr' |
| `selection` | Where clause | text, number or '=expr' |
| `parameters` | Parameters | text, number or '=expr' |
| `varRowCount` | Number of rows deleted | variable name (bare word) — output (output) |

#### Template

```yaml
- id: content_delete
  block: ContentDelete
  onComplete: <next block id>  # OK — next block after this action
  uri:  # Content URI — text, number or '=expr'
  selection:  # Where clause — text, number or '=expr'
  parameters:  # Parameters — text, number or '=expr'
  varRowCount:  # Number of rows deleted — variable name (bare word) — output
```

### ContentInsert

**Content insert** — Insert into a content provider.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/content_insert.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `uri` | Content URI | text, number or '=expr' |
| `values` | Values | text, number or '=expr' |
| `varRowUri` | URI of inserted content | variable name (bare word) — output (output) |

#### Template

```yaml
- id: content_insert
  block: ContentInsert
  onComplete: <next block id>  # OK — next block after this action
  uri:  # Content URI — text, number or '=expr'
  values:  # Values — text, number or '=expr'
  varRowUri:  # URI of inserted content — variable name (bare word) — output
```

### ContentOffer

**Content offer** — Offer content to other apps.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/content_offer.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `title` | Title | text, number or '=expr' |
| `mimeType` | Content MIME type | one of: `*/*` Any, `audio/*` Audio, `image/*` Image, `text/*` Text, `video/*` Video, `application/vnd.android.package-archive` APK, `application/vnd.com.llamalab.automate.flow` Automate flow, `application/json` JSON, `application/xml` XML |
| `varContentMimeType` | Content MIME type | variable name (bare word) — output (output) |

#### Template

```yaml
- id: content_offer
  block: ContentOffer
  onComplete: <next block id>  # OK — next block after this action
  title:  # Title — text, number or '=expr'
  mimeType:  # Content MIME type — */*=Any, audio/*=Audio, image/*=Image, text/*=Text, video/*=Video, application/vnd.android.package-archive=APK, …
  varContentMimeType:  # Content MIME type — variable name (bare word) — output
```

### ContentOfferResult

**Content offer result** — Give content offered to an app.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/content_offer_result.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `contentUri` | Content URI | text, number or '=expr' |
| `mimeType` | Content MIME type | text, number or '=expr' |
| `flags` | Flags | one of: `0x1` Grant URI read permission, `0x2` Grant URI write permission, `0x40` Grant persistent URI permission (Android 4.4+), `0x80` Grant prefix URI permission (Android 5+) |

#### Template

```yaml
- id: content_offer_result
  block: ContentOfferResult
  onComplete: <next block id>  # OK — next block after this action
  contentUri:  # Content URI — text, number or '=expr'
  mimeType:  # Content MIME type — text, number or '=expr'
  flags:  # Flags — 0x1=Grant URI read permission, 0x2=Grant URI write permission, 0x40=Grant persistent URI permission (Android 4.4+), 0x80=Grant prefix URI permission (Android 5+)
```

### ContentPick

**Content pick?** — Let user pick content provided by other apps.  
Group: Content · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/content_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `mimeType` | Content MIME type | one of: `*/*` Any, `audio/*` Audio, `image/*` Image, `text/*` Text, `video/*` Video, `application/vnd.android.package-archive` APK, `application/vnd.com.llamalab.automate.flow` Automate flow, `application/json` JSON, `application/xml` XML |
| `persistent` | Persistent (Android 4.4+) | true/false (stored as 1/0) or '=expr' |
| `varContentUri` | Content URI | variable name (bare word) — output (output) |
| `varContentMimeType` | Content MIME type | variable name (bare word) — output (output) |

#### Template

```yaml
- id: content_pick
  block: ContentPick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  mimeType:  # Content MIME type — */*=Any, audio/*=Audio, image/*=Image, text/*=Text, video/*=Video, application/vnd.android.package-archive=APK, …
  persistent:  # Persistent (Android 4.4+) — true/false (stored as 1/0) or '=expr'
  varContentUri:  # Content URI — variable name (bare word) — output
  varContentMimeType:  # Content MIME type — variable name (bare word) — output
```

### ContentProviderCall

**Content provider call** — Call a method on a content provider.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/content_provider_call.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `authority` | Provider authority | text, number or '=expr' |
| `method` | Call method | text, number or '=expr' |
| `arg` | Call argument | text, number or '=expr' |
| `extras` | Extras | text, number or '=expr' |
| `varResult` | Dictionary with result extras | variable name (bare word) — output (output) |

#### Template

```yaml
- id: content_provider_call
  block: ContentProviderCall
  onComplete: <next block id>  # OK — next block after this action
  authority:  # Provider authority — text, number or '=expr'
  method:  # Call method — text, number or '=expr'
  arg:  # Call argument — text, number or '=expr'
  extras:  # Extras — text, number or '=expr'
  varResult:  # Dictionary with result extras — variable name (bare word) — output
```

### ContentQuery

**Content query** — Query a content provider.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/content_query.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `uri` | Content URI | text, number or '=expr' |
| `projection` | Columns | text, number or '=expr' |
| `selection` | Where clause | text, number or '=expr' |
| `parameters` | Parameters | text, number or '=expr' |
| `sortOrder` | Order by | text, number or '=expr' |
| `offset` | Offset | text, number or '=expr' |
| `limit` | Limit | text, number or '=expr' |
| `resultType` | Result type | one of: `1` Rows as arrays, `2` Rows as dictionaries, `5` Concatenated rows |
| `columnResultType` | Column result types | one of: `0` Default, `1` Bigint, `2` Text |
| `varResult` | Result of requested type | variable name (bare word) — output (output) |

#### Template

```yaml
- id: content_query
  block: ContentQuery
  onComplete: <next block id>  # OK — next block after this action
  uri:  # Content URI — text, number or '=expr'
  projection:  # Columns — text, number or '=expr'
  selection:  # Where clause — text, number or '=expr'
  parameters:  # Parameters — text, number or '=expr'
  sortOrder:  # Order by — text, number or '=expr'
  offset:  # Offset — text, number or '=expr'
  limit:  # Limit — text, number or '=expr'
  resultType:  # Result type — 1=Rows as arrays, 2=Rows as dictionaries, 5=Concatenated rows
  columnResultType:  # Column result types — 0=Default, 1=Bigint, 2=Text
  varResult:  # Result of requested type — variable name (bare word) — output
```

### ContentRead

**Content read** — Copy content to external storage.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/content_read.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `sourceUri` | Content URI | text, number or '=expr' |
| `targetPath` | Destination path | file path text or '=expr' |
| `varContentFile` | Content file | variable name (bare word) — output (output) |
| `varContentDisplayName` | Content display name | variable name (bare word) — output (output) |
| `varContentMimeType` | Content MIME type | variable name (bare word) — output (output) |

#### Template

```yaml
- id: content_read
  block: ContentRead
  onComplete: <next block id>  # OK — next block after this action
  sourceUri:  # Content URI — text, number or '=expr'
  targetPath:  # Destination path — file path text or '=expr'
  varContentFile:  # Content file — variable name (bare word) — output
  varContentDisplayName:  # Content display name — variable name (bare word) — output
  varContentMimeType:  # Content MIME type — variable name (bare word) — output
```

### ContentShared

**Content shared** — Await content shared from within another app.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/content_shared.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `title` | Title | text, number or '=expr' |
| `mimeType` | Content MIME type | one of: `*/*` Any, `audio/*` Audio, `image/*` Image, `text/*` Text, `video/*` Video, `application/vnd.android.package-archive` APK, `application/vnd.com.llamalab.automate.flow` Automate flow, `application/json` JSON, `application/xml` XML |
| `multiple` | Multiple | true/false (stored as 1/0) or '=expr' |
| `varContentText` | Content text | variable name (bare word) — output (output) |
| `varContentSubject` | Content subject | variable name (bare word) — output (output) |
| `varContentUri` | Content URI | variable name (bare word) — output (output) |
| `varContentMimeType` | Content MIME type | variable name (bare word) — output (output) |

#### Template

```yaml
- id: content_shared
  block: ContentShared
  onComplete: <next block id>  # OK — next block after this action
  title:  # Title — text, number or '=expr'
  mimeType:  # Content MIME type — */*=Any, audio/*=Audio, image/*=Image, text/*=Text, video/*=Video, application/vnd.android.package-archive=APK, …
  multiple:  # Multiple — true/false (stored as 1/0) or '=expr'
  varContentText:  # Content text — variable name (bare word) — output
  varContentSubject:  # Content subject — variable name (bare word) — output
  varContentUri:  # Content URI — variable name (bare word) — output
  varContentMimeType:  # Content MIME type — variable name (bare word) — output
```

### ContentUpdate

**Content update** — Update a content provider.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/content_update.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `uri` | Content URI | text, number or '=expr' |
| `selection` | Where clause | text, number or '=expr' |
| `parameters` | Parameters | text, number or '=expr' |
| `values` | Values | text, number or '=expr' |
| `varRowCount` | Number of rows updated | variable name (bare word) — output (output) |

#### Template

```yaml
- id: content_update
  block: ContentUpdate
  onComplete: <next block id>  # OK — next block after this action
  uri:  # Content URI — text, number or '=expr'
  selection:  # Where clause — text, number or '=expr'
  parameters:  # Parameters — text, number or '=expr'
  values:  # Values — text, number or '=expr'
  varRowCount:  # Number of rows updated — variable name (bare word) — output
```

### ContentView

**Content view** — View a file, web page, contact or any other content.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/content_view.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `uri` | Content URI | text, number or '=expr' |
| `mimeType` | Content MIME type | text, number or '=expr' |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `chooser` | Chooser | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: content_view
  block: ContentView
  onComplete: <next block id>  # OK — next block after this action
  uri:  # Content URI — text, number or '=expr'
  mimeType:  # Content MIME type — text, number or '=expr'
  packageName:  # Package — app package name text, e.g. com.android.chrome
  chooser:  # Chooser — true/false (stored as 1/0) or '=expr'
```

### ContentWrite

**Content write** — Copy content from external storage.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/content_write.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `sourcePath` | Source path | file path text or '=expr' |
| `targetUri` | Content URI | text, number or '=expr' |
| `openMode` | Open mode | one of: `w` Write, `wa` Write & append, `wt` Write & truncate |

#### Template

```yaml
- id: content_write
  block: ContentWrite
  onComplete: <next block id>  # OK — next block after this action
  sourcePath:  # Source path — file path text or '=expr'
  targetUri:  # Content URI — text, number or '=expr'
  openMode:  # Open mode — w=Write, wa=Write & append, wt=Write & truncate
```

### DatabaseModify

**Database modify** — Execute a statement that modifies an SQLite database.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/database_modify.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `databaseFile` | Database file | file path text or '=expr' |
| `statement` | Statement | text, number or '=expr' |
| `parameters` | Parameters | text, number or '=expr' |
| `resultType` | Result type | one of: `0` Nothing, `3` Id of inserted row, `4` Number of rows affected |
| `varResult` | Result of requested type | variable name (bare word) — output (output) |

#### Template

```yaml
- id: database_modify
  block: DatabaseModify
  onComplete: <next block id>  # OK — next block after this action
  databaseFile:  # Database file — file path text or '=expr'
  statement:  # Statement — text, number or '=expr'
  parameters:  # Parameters — text, number or '=expr'
  resultType:  # Result type — 0=Nothing, 3=Id of inserted row, 4=Number of rows affected
  varResult:  # Result of requested type — variable name (bare word) — output
```

### DatabaseQuery

**Database query** — Query an SQLite database.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/database_query.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `databaseFile` | Database file | file path text or '=expr' |
| `statement` | Statement | text, number or '=expr' |
| `parameters` | Parameters | text, number or '=expr' |
| `resultType` | Result type | one of: `0` Nothing, `1` Rows as arrays, `2` Rows as dictionaries, `5` Concatenated rows |
| `varResult` | Result of requested type | variable name (bare word) — output (output) |
| `columnResultType` | Column result types | one of: `0` Default, `1` Bigint, `2` Text |

#### Template

```yaml
- id: database_query
  block: DatabaseQuery
  onComplete: <next block id>  # OK — next block after this action
  databaseFile:  # Database file — file path text or '=expr'
  statement:  # Statement — text, number or '=expr'
  parameters:  # Parameters — text, number or '=expr'
  resultType:  # Result type — 0=Nothing, 1=Rows as arrays, 2=Rows as dictionaries, 5=Concatenated rows
  varResult:  # Result of requested type — variable name (bare word) — output
  columnResultType:  # Column result types — 0=Default, 1=Bigint, 2=Text
```

### KeyChainAliasPick

**Keychain credentials pick** — Let user pick cryptographic credentials.  
Group: Content · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/keychain_alias_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `preselectedAlias` | Pre-selected keychain alias | text, number or '=expr' |
| `keyTypes` | Key types | one of: `RSA` RSA, `EC` EC, `AES` AES, `HmacSHA1` HMAC-SHA1, `HmacSHA224` HMAC-SHA224, `HmacSHA256` HMAC-SHA256, `HmacSHA384` HMAC-SHA384, `HmacSHA512` HMAC-SHA512 |
| `issuers` | Issuer | text, number or '=expr' |
| `varAlias` | Picked keychain alias | variable name (bare word) — output (output) |

#### Template

```yaml
- id: key_chain_alias_pick
  block: KeyChainAliasPick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  preselectedAlias:  # Pre-selected keychain alias — text, number or '=expr'
  keyTypes:  # Key types — RSA=RSA, EC=EC, AES=AES, HmacSHA1=HMAC-SHA1, HmacSHA224=HMAC-SHA224, HmacSHA256=HMAC-SHA256, …
  issuers:  # Issuer — text, number or '=expr'
  varAlias:  # Picked keychain alias — variable name (bare word) — output
```

### TimerAdd

**Timer add** — Set a timer in the Clock app.  
Group: Content · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/timer_add.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `duration` | Duration | number of seconds or '=expr' |
| `label` | Label | text, number or '=expr' |

#### Template

```yaml
- id: timer_add
  block: TimerAdd
  onComplete: <next block id>  # OK — next block after this action
  duration:  # Duration — number of seconds or '=expr'
  label:  # Label — text, number or '=expr'
```

## Camera & sound

### AudioDeviceConnected

**Audio device connected?** — Check if an audio device is connected.  
Group: Camera & sound · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/audio_device_connected.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` |  | one of: `0` Immediately, `1` When changed; app default `1` |
| `deviceType` | Device type | one of: `0` Unknown, `1` Built-in earphone, `2` Built-in speaker, `3` Wired headset, `4` Wired headphones, `5` Line analog, `6` Line digital, `7` Bluetooth SCO, `8` Bluetooth A2DP, `9` HDMI, `10` HDMI ARC (Audio Return Channel), `11` USB device, `12` USB accessory, `13` Dock, `14` FM, `15` Built-in mic, `16` FM tuner, `17` TV tuner, `18` Telephony, `19` AUX line, `20` IP, `21` BUS, `22` USB headset (Android 8+), `23` Hearing aid (Android 9+), `24` Built-in speaker safe (Android 11+), `25` Remote submix (Android 12+), `26` BLE headset (Android 12+), `27` BLE speaker (Android 12+), `28` Echo cancellation loopback reference (Android 12+), `29` HDMI EARC (Enhanced Audio Return Channel) (Android 12+), `30` BLE broadcast (Android 13+), `31` Dock analog (Android 14+), `32` Multichannel group (Android 16+) |
| `deviceMode` | Device mode | one of: `1` Input, `2` Output; app default `3` |
| `deviceBrand` | Device brand | text, number or '=expr' |
| `deviceAddress` | Device address (Android 9+) | text, number or '=expr' |
| `varConnectedDeviceType` | Connected device type | variable name (bare word) — output (output) |
| `varConnectedDeviceMode` | Connected device mode | variable name (bare word) — output (output) |
| `varConnectedDeviceBrand` | Connected device brand | variable name (bare word) — output (output) |
| `varConnectedDeviceAddress` | Connected device address (Android 9+) | variable name (bare word) — output (output) |
| `varConnectedDeviceId` | Connected device id | variable name (bare word) — output (output) |

#### Template

```yaml
- id: audio_device_connected
  block: AudioDeviceConnected
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  #  — 0=Immediately, 1=When changed
  deviceType:  # Device type — 0=Unknown, 1=Built-in earphone, 2=Built-in speaker, 3=Wired headset, 4=Wired headphones, 5=Line analog, …
  deviceMode: 3  # Device mode — 1=Input, 2=Output
  deviceBrand:  # Device brand — text, number or '=expr'
  deviceAddress:  # Device address (Android 9+) — text, number or '=expr'
  varConnectedDeviceType:  # Connected device type — variable name (bare word) — output
  varConnectedDeviceMode:  # Connected device mode — variable name (bare word) — output
  varConnectedDeviceBrand:  # Connected device brand — variable name (bare word) — output
  varConnectedDeviceAddress:  # Connected device address (Android 9+) — variable name (bare word) — output
  varConnectedDeviceId:  # Connected device id — variable name (bare word) — output
```

### AudioDeviceRecording

**Audio device recording?** — Check if an audio device is recording.  
Group: Camera & sound · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/audio_device_recording.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` |  | one of: `0` Immediately, `1` When changed; app default `1` |
| `deviceType` | Device type | one of: `0` Unknown, `1` Built-in earphone, `2` Built-in speaker, `3` Wired headset, `4` Wired headphones, `5` Line analog, `6` Line digital, `7` Bluetooth SCO, `8` Bluetooth A2DP, `9` HDMI, `10` HDMI ARC (Audio Return Channel), `11` USB device, `12` USB accessory, `13` Dock, `14` FM, `15` Built-in mic, `16` FM tuner, `17` TV tuner, `18` Telephony, `19` AUX line, `20` IP, `21` BUS, `22` USB headset (Android 8+), `23` Hearing aid (Android 9+), `24` Built-in speaker safe (Android 11+), `25` Remote submix (Android 12+), `26` BLE headset (Android 12+), `27` BLE speaker (Android 12+), `28` Echo cancellation loopback reference (Android 12+), `29` HDMI EARC (Enhanced Audio Return Channel) (Android 12+), `30` BLE broadcast (Android 13+), `31` Dock analog (Android 14+), `32` Multichannel group (Android 16+) |
| `deviceBrand` | Device brand | text, number or '=expr' |
| `audioSource` | Audio source | one of: `0` Default, `1` Microphone, `2` Voice uplink, `3` Voice downlink, `4` Voice call, `5` Camcorder, `6` Voice recognition, `7` Voice communication, `8` Remote submix (Android 4.4+) |
| `varRecordingDeviceType` | Recording device type | variable name (bare word) — output (output) |
| `varRecordingDeviceBrand` | Recording device brand | variable name (bare word) — output (output) |
| `varRecordedAudioSource` | Recorded audio source | variable name (bare word) — output (output) |

#### Template

```yaml
- id: audio_device_recording
  block: AudioDeviceRecording
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  #  — 0=Immediately, 1=When changed
  deviceType:  # Device type — 0=Unknown, 1=Built-in earphone, 2=Built-in speaker, 3=Wired headset, 4=Wired headphones, 5=Line analog, …
  deviceBrand:  # Device brand — text, number or '=expr'
  audioSource:  # Audio source — 0=Default, 1=Microphone, 2=Voice uplink, 3=Voice downlink, 4=Voice call, 5=Camcorder, …
  varRecordingDeviceType:  # Recording device type — variable name (bare word) — output
  varRecordingDeviceBrand:  # Recording device brand — variable name (bare word) — output
  varRecordedAudioSource:  # Recorded audio source — variable name (bare word) — output
```

### AudioPlayerControl

**Audio player control** — Control an audio player.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/audio_player_control.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `command` | Command | one of: `0x2` Play/Pause, `0x4` Stop, `0x8` Next, `0x10` Previous, `0x20` Rewind, `0x40` Fast forward, `0x80` Play, `0x100` Pause, `0x1000000` Seek to; app default `0` |
| `position` | Seek position | number of seconds or '=expr' |
| `method` | Method | one of: `0` Broadcast, `1` Media button, `2` Transport controls (Android 5+); app default `0` |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `className` | Receiver class | text, number or '=expr' |

#### Template

```yaml
- id: audio_player_control
  block: AudioPlayerControl
  onComplete: <next block id>  # OK — next block after this action
  command: 0  # Command — 0x2=Play/Pause, 0x4=Stop, 0x8=Next, 0x10=Previous, 0x20=Rewind, 0x40=Fast forward, …
  position:  # Seek position — number of seconds or '=expr'
  method: 0  # Method — 0=Broadcast, 1=Media button, 2=Transport controls (Android 5+)
  packageName:  # Package — app package name text, e.g. com.android.chrome
  className:  # Receiver class — text, number or '=expr'
```

### AudioRecordStart

**Audio record** — Start recording audio.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/audio_record_start.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When completed; app default `1` |
| `source` | Audio source | one of: `0` Default, `1` Microphone, `2` Voice uplink, `3` Voice downlink, `4` Voice call, `5` Camcorder, `6` Voice recognition, `7` Voice communication, `8` Remote submix (Android 4.4+) |
| `audioDeviceId` | Audio device (Android 9+) | one of the choices (value or title) or '=expr' |
| `focus` | Audio focus | one of: `0` None, `1` Normal, `2` Transient, `3` Transient may duck, `4` Transient exclusive (Android 4.4+) |
| `encoding` | Audio encoding | one of: `0` AMR-NB/3GPP (speech), `1` AMR-WB/3GPP (speech), `2` AAC-LC, `3` HE-AAC (Android 4.1+), `4` AAC-ELD (Android 4.1+) |
| `quality` | Audio quality | text, number or '=expr' |
| `maxDuration` | Maximum duration | number of seconds or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `targetPath` | Destination path | file path text or '=expr' |
| `varAudioFile` | Audio file | variable name (bare word) — output (output) |

#### Template

```yaml
- id: audio_record_start
  block: AudioRecordStart
  onComplete: <next block id>  # OK — next block after this action
  continuity: 1  # Proceed — 0=Immediately, 1=When completed
  source:  # Audio source — 0=Default, 1=Microphone, 2=Voice uplink, 3=Voice downlink, 4=Voice call, 5=Camcorder, …
  audioDeviceId:  # Audio device (Android 9+) — one of the choices (value or title) or '=expr'
  focus:  # Audio focus — 0=None, 1=Normal, 2=Transient, 3=Transient may duck, 4=Transient exclusive (Android 4.4+)
  encoding:  # Audio encoding — 0=AMR-NB/3GPP (speech), 1=AMR-WB/3GPP (speech), 2=AAC-LC, 3=HE-AAC (Android 4.1+), 4=AAC-ELD (Android 4.1+)
  quality:  # Audio quality — text, number or '=expr'
  maxDuration:  # Maximum duration — number of seconds or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  targetPath:  # Destination path — file path text or '=expr'
  varAudioFile:  # Audio file — variable name (bare word) — output
```

### AudioRecordStop

**Audio record stop** — Stop ongoing audio recording.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/audio_record_stop.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |

#### Template

```yaml
- id: audio_record_stop
  block: AudioRecordStop
  onComplete: <next block id>  # OK — next block after this action
```

### AudioStreamMuted

**Audio stream muted?** — Check if an audio stream is muted.  
Group: Camera & sound · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/audio_stream_muted.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `stream` | Audio stream | one of: `0` Voice call, `1` System, `2` Ring, `3` Music, `4` Alarm, `5` Notification, `6` Bluetooth SCO, `7` System (enforced), `8` DTMF, `9` Text-To-Speech, `10` Accessibility (Android 8+) |

#### Template

```yaml
- id: audio_stream_muted
  block: AudioStreamMuted
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  stream:  # Audio stream — 0=Voice call, 1=System, 2=Ring, 3=Music, 4=Alarm, 5=Notification, …
```

### AudioStreamSetMute

**Audio stream set mute** — Mute or unmute an audio stream.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/audio_stream_set_mute.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | State | one of: `1` Mute, `0` Unmute |
| `stream` | Audio stream | one of: `0` Voice call, `1` System, `2` Ring, `3` Music, `4` Alarm, `5` Notification, `6` Bluetooth SCO, `7` System (enforced), `8` DTMF, `9` Text-To-Speech, `10` Accessibility (Android 8+) |
| `playSound` | Test sound | true/false (stored as 1/0) or '=expr' |
| `showPopup` | Popup | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: audio_stream_set_mute
  block: AudioStreamSetMute
  onComplete: <next block id>  # OK — next block after this action
  state:  # State — 1=Mute, 0=Unmute
  stream:  # Audio stream — 0=Voice call, 1=System, 2=Ring, 3=Music, 4=Alarm, 5=Notification, …
  playSound:  # Test sound — true/false (stored as 1/0) or '=expr'
  showPopup:  # Popup — true/false (stored as 1/0) or '=expr'
```

### AudioVolume

**Audio volume?** — Check audio volume.  
Group: Camera & sound · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/audio_volume.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum volume | text, number or '=expr' |
| `maxLevel` | Maximum volume | text, number or '=expr' |
| `varLevel` | Current volume | variable name (bare word) — output (output) |
| `stream` | Audio stream | one of: `0` Voice call, `1` System, `2` Ring, `3` Music, `4` Alarm, `5` Notification, `6` Bluetooth SCO, `7` System (enforced), `8` DTMF, `9` Text-To-Speech, `10` Accessibility (Android 8+) |

#### Template

```yaml
- id: audio_volume
  block: AudioVolume
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum volume — text, number or '=expr'
  maxLevel:  # Maximum volume — text, number or '=expr'
  varLevel:  # Current volume — variable name (bare word) — output
  stream:  # Audio stream — 0=Voice call, 1=System, 2=Ring, 3=Music, 4=Alarm, 5=Notification, …
```

### AudioVolumeSet

**Audio volume set** — Set audio volume.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/audio_volume_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `stream` | Audio stream | one of: `0` Voice call, `1` System, `2` Ring, `3` Music, `4` Alarm, `5` Notification, `6` Bluetooth SCO, `7` System (enforced), `8` DTMF, `9` Text-To-Speech, `10` Accessibility (Android 8+) |
| `level` | Volume | text, number or '=expr' |
| `playSound` | Test sound | true/false (stored as 1/0) or '=expr' |
| `showPopup` | Popup | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: audio_volume_set
  block: AudioVolumeSet
  onComplete: <next block id>  # OK — next block after this action
  stream:  # Audio stream — 0=Voice call, 1=System, 2=Ring, 3=Music, 4=Alarm, 5=Notification, …
  level:  # Volume — text, number or '=expr'
  playSound:  # Test sound — true/false (stored as 1/0) or '=expr'
  showPopup:  # Popup — true/false (stored as 1/0) or '=expr'
```

### BarcodeScan

**Barcode scan** — Scan an image for barcodes.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/barcode_scan.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `uri` | Image URI | text, number or '=expr' |
| `formats` | Barcode format | one of: `0x1` Code 128, `0x2` Code 39, `0x4` Code 93, `0x8` Codabar, `0x10` Data Matrix, `0x20` EAN-13, `0x40` EAN-8, `0x80` Interleaved 2 of 5 (ITF), `0x100` QR code, `0x200` UPC-A, `0x400` UPC-E, `0x800` PDF-417, `0x1000` AZTEC |
| `varRawValues` | Array of content | variable name (bare word) — output (output) |
| `varFormats` | Array of formats | variable name (bare word) — output (output) |
| `varBoundingBoxes` | Array of bounding boxes | variable name (bare word) — output (output) |

#### Template

```yaml
- id: barcode_scan
  block: BarcodeScan
  onComplete: <next block id>  # OK — next block after this action
  uri:  # Image URI — text, number or '=expr'
  formats:  # Barcode format — 0x1=Code 128, 0x2=Code 39, 0x4=Code 93, 0x8=Codabar, 0x10=Data Matrix, 0x20=EAN-13, …
  varRawValues:  # Array of content — variable name (bare word) — output
  varFormats:  # Array of formats — variable name (bare word) — output
  varBoundingBoxes:  # Array of bounding boxes — variable name (bare word) — output
```

### BluetoothDeviceActiveSet

**Bluetooth device active set** — Set active Bluetooth device, e.g. for audio routing.  
Group: Camera & sound · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/bluetooth_device_active_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `profile` | Device profile | one of: `1` Headset & Hands-free (HSP/HFP), `2` Multimedia audio (A2DP), `21` Hearing aid (ASHA) (Android 9+), `22` Low energy audio (LEA) (Android 12+) |
| `deviceAddress` | Device address | text, number or '=expr' |
| `deviceName` | Device name | text, number or '=expr' |

#### Template

```yaml
- id: bluetooth_device_active_set
  block: BluetoothDeviceActiveSet
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  profile:  # Device profile — 1=Headset & Hands-free (HSP/HFP), 2=Multimedia audio (A2DP), 21=Hearing aid (ASHA) (Android 9+), 22=Low energy audio (LEA) (Android 12+)
  deviceAddress:  # Device address — text, number or '=expr'
  deviceName:  # Device name — text, number or '=expr'
```

### BluetoothScoSetState

**Bluetooth SCO set state** — Enable or disable Bluetooth SCO audio routing.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/bluetooth_sco_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Bluetooth SCO | one of: `1` On, `0` Off |
| `reenable` | Keep enabled | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: bluetooth_sco_set_state
  block: BluetoothScoSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # Bluetooth SCO — 1=On, 0=Off
  reenable:  # Keep enabled — true/false (stored as 1/0) or '=expr'
```

### CameraAvailable

**Camera available?** — Check if a camera is available.  
Group: Camera & sound · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/camera_available.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `cameraId` | Camera | one of the choices (value or title) or '=expr' |
| `varCameraId` | Camera id | variable name (bare word) — output (output) |

#### Template

```yaml
- id: camera_available
  block: CameraAvailable
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  cameraId:  # Camera — one of the choices (value or title) or '=expr'
  varCameraId:  # Camera id — variable name (bare word) — output
```

### CaptureImage

**Capture image** — Start a Camera app and wait for the user to take a picture.  
Group: Camera & sound · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/capture_image.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `targetPath` | Destination path | file path text or '=expr' |
| `varImageFile` | Image file | variable name (bare word) — output (output) |

#### Template

```yaml
- id: capture_image
  block: CaptureImage
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  packageName:  # Package — app package name text, e.g. com.android.chrome
  targetPath:  # Destination path — file path text or '=expr'
  varImageFile:  # Image file — variable name (bare word) — output
```

### CaptureVideo

**Capture video** — Start a Camera app and wait for the user to record a video.  
Group: Camera & sound · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/capture_video.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `targetPath` | Destination path | file path text or '=expr' |
| `quality` | Video quality | text, number or '=expr' |
| `maxDuration` | Maximum duration | number of seconds or '=expr' |
| `maxFileSize` | Maximum file size | text, number or '=expr' |
| `varVideoFile` | Video file | variable name (bare word) — output (output) |

#### Template

```yaml
- id: capture_video
  block: CaptureVideo
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  packageName:  # Package — app package name text, e.g. com.android.chrome
  targetPath:  # Destination path — file path text or '=expr'
  quality:  # Video quality — text, number or '=expr'
  maxDuration:  # Maximum duration — number of seconds or '=expr'
  maxFileSize:  # Maximum file size — text, number or '=expr'
  varVideoFile:  # Video file — variable name (bare word) — output
```

### FlashlightEnabled

**Flashlight enabled?** — Check if camera flash LED light is enabled.  
Group: Camera & sound · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/flashlight_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `cameraId` | Camera | one of the choices (value or title) or '=expr' |

#### Template

```yaml
- id: flashlight_enabled
  block: FlashlightEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  cameraId:  # Camera — one of the choices (value or title) or '=expr'
```

### FlashlightSetState

**Flashlight set state** — Turn on or off the camera flash LED light.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/flashlight_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Flashlight | one of: `1` On, `0` Off |
| `cameraId` | Camera | one of the choices (value or title) or '=expr' |
| `strength` | Strength (Android 13+) | text, number or '=expr' |

#### Template

```yaml
- id: flashlight_set_state
  block: FlashlightSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # Flashlight — 1=On, 0=Off
  cameraId:  # Camera — one of the choices (value or title) or '=expr'
  strength:  # Strength (Android 13+) — text, number or '=expr'
```

### HotwordDetected

**Hotword detected** — Await a spoken hotword.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/hotword_detected.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |

#### Template

```yaml
- id: hotword_detected
  block: HotwordDetected
  onComplete: <next block id>  # OK — next block after this action
```

### ImageCrop

**Image crop** — Crop an image.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/image_crop.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `croppedLeft` | Crop left | text, number or '=expr' |
| `croppedTop` | Crop top | text, number or '=expr' |
| `croppedWidth` | Cropped width | text, number or '=expr' |
| `croppedHeight` | Cropped height | text, number or '=expr' |
| `varResultWidth` | Resulting width (pixels) | variable name (bare word) — output (output) |
| `varResultHeight` | Resulting height (pixels) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: image_crop
  block: ImageCrop
  onComplete: <next block id>  # OK — next block after this action
  croppedLeft:  # Crop left — text, number or '=expr'
  croppedTop:  # Crop top — text, number or '=expr'
  croppedWidth:  # Cropped width — text, number or '=expr'
  croppedHeight:  # Cropped height — text, number or '=expr'
  varResultWidth:  # Resulting width (pixels) — variable name (bare word) — output
  varResultHeight:  # Resulting height (pixels) — variable name (bare word) — output
```

### ImageFlip

**Image flip** — Flip an image.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/image_flip.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `axis` | Flip | one of: `1` Vertically, `2` Horizontally |

#### Template

```yaml
- id: image_flip
  block: ImageFlip
  onComplete: <next block id>  # OK — next block after this action
  axis:  # Flip — 1=Vertically, 2=Horizontally
```

### ImageLoad

**Image load** — Decode an image into an memory bitmap.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/image_load.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `uri` | Content URI | text, number or '=expr' |
| `varWidth` | Width (pixels) | variable name (bare word) — output (output) |
| `varHeight` | Height (pixels) | variable name (bare word) — output (output) |
| `varMimeType` | MIME type | variable name (bare word) — output (output) |

#### Template

```yaml
- id: image_load
  block: ImageLoad
  onComplete: <next block id>  # OK — next block after this action
  uri:  # Content URI — text, number or '=expr'
  varWidth:  # Width (pixels) — variable name (bare word) — output
  varHeight:  # Height (pixels) — variable name (bare word) — output
  varMimeType:  # MIME type — variable name (bare word) — output
```

### ImageRescale

**Image rescale** — Rescale an image.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/image_rescale.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `scaledWidth` | Scaled width | text, number or '=expr' |
| `scaledHeight` | Scaled height | text, number or '=expr' |
| `varResultWidth` | Resulting width (pixels) | variable name (bare word) — output (output) |
| `varResultHeight` | Resulting height (pixels) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: image_rescale
  block: ImageRescale
  onComplete: <next block id>  # OK — next block after this action
  scaledWidth:  # Scaled width — text, number or '=expr'
  scaledHeight:  # Scaled height — text, number or '=expr'
  varResultWidth:  # Resulting width (pixels) — variable name (bare word) — output
  varResultHeight:  # Resulting height (pixels) — variable name (bare word) — output
```

### ImageRotate

**Image rotate** — Rotate an image.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/image_rotate.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `rotation` | Rotation | text, number or '=expr' |
| `varResultWidth` | Resulting width (pixels) | variable name (bare word) — output (output) |
| `varResultHeight` | Resulting height (pixels) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: image_rotate
  block: ImageRotate
  onComplete: <next block id>  # OK — next block after this action
  rotation:  # Rotation — text, number or '=expr'
  varResultWidth:  # Resulting width (pixels) — variable name (bare word) — output
  varResultHeight:  # Resulting height (pixels) — variable name (bare word) — output
```

### ImageSampleColor

**Image sample color** — Sample color of pixels in an image.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/image_sample_color.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `centerX` | Sample X | text, number or '=expr' |
| `centerY` | Sample Y | text, number or '=expr' |
| `sampleSize` | Sample size | text, number or '=expr' |
| `varColorModel` | Color model | variable name (bare word) — output (output) |
| `varSampledComponents` | Sampled color components | variable name (bare word) — output (output) |
| `varSampledAlpha` | Sampled alpha | variable name (bare word) — output (output) |

#### Template

```yaml
- id: image_sample_color
  block: ImageSampleColor
  onComplete: <next block id>  # OK — next block after this action
  centerX:  # Sample X — text, number or '=expr'
  centerY:  # Sample Y — text, number or '=expr'
  sampleSize:  # Sample size — text, number or '=expr'
  varColorModel:  # Color model — variable name (bare word) — output
  varSampledComponents:  # Sampled color components — variable name (bare word) — output
  varSampledAlpha:  # Sampled alpha — variable name (bare word) — output
```

### ImageUnload

**Image unload** — Free bitmap held in memory.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/image_unload.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |

#### Template

```yaml
- id: image_unload
  block: ImageUnload
  onComplete: <next block id>  # OK — next block after this action
```

### ImageWrite

**Image write** — Encode a memory bitmap to an image file.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/image_write.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `targetPath` | Destination path | file path text or '=expr' |
| `mimeType` | MIME type | one of: `image/jpeg` JPEG, `image/png` PNG |
| `quality` | JPEG quality | text, number or '=expr' |
| `varImageFile` | Image file | variable name (bare word) — output (output) |

#### Template

```yaml
- id: image_write
  block: ImageWrite
  onComplete: <next block id>  # OK — next block after this action
  targetPath:  # Destination path — file path text or '=expr'
  mimeType:  # MIME type — image/jpeg=JPEG, image/png=PNG
  quality:  # JPEG quality — text, number or '=expr'
  varImageFile:  # Image file — variable name (bare word) — output
```

### MediaPlaying

**Media playing?** — Check audio or video playback.  
Group: Camera & sound · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/media_playing.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `packageName` | Media player package (Android 5+) | app package name text, e.g. com.android.chrome |
| `varTitle` | Media title | variable name (bare word) — output (output) |
| `varAlbum` | Media album | variable name (bare word) — output (output) |
| `varArtist` | Media artist | variable name (bare word) — output (output) |
| `varArtworkUri` | Media artwork URI (Android 5+) | variable name (bare word) — output (output) |
| `varDuration` | Media duration | variable name (bare word) — output (output) |
| `varPosition` | Current position | variable name (bare word) — output (output) |
| `varPackageName` | Media player package (Android 5+) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: media_playing
  block: MediaPlaying
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  packageName:  # Media player package (Android 5+) — app package name text, e.g. com.android.chrome
  varTitle:  # Media title — variable name (bare word) — output
  varAlbum:  # Media album — variable name (bare word) — output
  varArtist:  # Media artist — variable name (bare word) — output
  varArtworkUri:  # Media artwork URI (Android 5+) — variable name (bare word) — output
  varDuration:  # Media duration — variable name (bare word) — output
  varPosition:  # Current position — variable name (bare word) — output
  varPackageName:  # Media player package (Android 5+) — variable name (bare word) — output
```

### MediaStoreAdd

**Media store add** — Add files to the media store, Gallery and Music app.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/media_store_add.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `path` | Path | file path text or '=expr' |

#### Template

```yaml
- id: media_store_add
  block: MediaStoreAdd
  onComplete: <next block id>  # OK — next block after this action
  path:  # Path — file path text or '=expr'
```

### MediaStoreRemove

**Media store remove** — Remove files from the media store, Gallery and Music app.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/media_store_remove.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `path` | Path | file path text or '=expr' |

#### Template

```yaml
- id: media_store_remove
  block: MediaStoreRemove
  onComplete: <next block id>  # OK — next block after this action
  path:  # Path — file path text or '=expr'
```

### MediaTagsRead

**Media tags read** — Read metadata tags from media content.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/media_tags_read.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `uri` | Content URI | text, number or '=expr' |
| `varTitle` | Media title | variable name (bare word) — output (output) |
| `varAlbum` | Media album | variable name (bare word) — output (output) |
| `varArtist` | Media artist | variable name (bare word) — output (output) |
| `varGenre` | Media genre | variable name (bare word) — output (output) |
| `varDuration` | Media duration | variable name (bare word) — output (output) |
| `varTrackNumber` | Media track number | variable name (bare word) — output (output) |
| `varReleaseDate` | Media release date (timestamp) | variable name (bare word) — output (output) |
| `varLatitude` | Media latitude | variable name (bare word) — output (output) |
| `varLongitude` | Media longitude | variable name (bare word) — output (output) |
| `varOrientation` | Media orientation | variable name (bare word) — output (output) |

#### Template

```yaml
- id: media_tags_read
  block: MediaTagsRead
  onComplete: <next block id>  # OK — next block after this action
  uri:  # Content URI — text, number or '=expr'
  varTitle:  # Media title — variable name (bare word) — output
  varAlbum:  # Media album — variable name (bare word) — output
  varArtist:  # Media artist — variable name (bare word) — output
  varGenre:  # Media genre — variable name (bare word) — output
  varDuration:  # Media duration — variable name (bare word) — output
  varTrackNumber:  # Media track number — variable name (bare word) — output
  varReleaseDate:  # Media release date (timestamp) — variable name (bare word) — output
  varLatitude:  # Media latitude — variable name (bare word) — output
  varLongitude:  # Media longitude — variable name (bare word) — output
  varOrientation:  # Media orientation — variable name (bare word) — output
```

### MicrophoneMuted

**Microphone muted?** — Check if microphone is muted.  
Group: Camera & sound · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/microphone_muted.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed (Android 9+); app default `0` |

#### Template

```yaml
- id: microphone_muted
  block: MicrophoneMuted
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 0  # Proceed — 0=Immediately, 1=When changed (Android 9+)
```

### MicrophoneSetMute

**Microphone set mute** — Mute or unmute the microphone.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/microphone_set_mute.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Microphone | one of: `1` Mute, `0` Unmute |

#### Template

```yaml
- id: microphone_set_mute
  block: MicrophoneSetMute
  onComplete: <next block id>  # OK — next block after this action
  state:  # Microphone — 1=Mute, 0=Unmute
```

### QrCodeGenerate

**QR code generate** — Generate an QR code image.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/qrcode_generate.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `content` | Content | text, number or '=expr' |
| `errorCorrectionLevel` | Error correction | one of: `0` Low, `1` Medium, `2` Quartile, `3` High |
| `padding` | Padding | text, number or '=expr' |
| `targetPath` | Destination path | file path text or '=expr' |
| `mimeType` | MIME type | one of: `image/png` PNG, `image/svg+xml` SVG |
| `varImageFile` | Image file | variable name (bare word) — output (output) |

#### Template

```yaml
- id: qr_code_generate
  block: QrCodeGenerate
  onComplete: <next block id>  # OK — next block after this action
  content:  # Content — text, number or '=expr'
  errorCorrectionLevel:  # Error correction — 0=Low, 1=Medium, 2=Quartile, 3=High
  padding:  # Padding — text, number or '=expr'
  targetPath:  # Destination path — file path text or '=expr'
  mimeType:  # MIME type — image/png=PNG, image/svg+xml=SVG
  varImageFile:  # Image file — variable name (bare word) — output
```

### RingtonePick

**Ringtone pick?** — Let user pick a ringtone sound.  
Group: Camera & sound · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/ringtone_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `ringtoneTypes` | Ringtone types | one of: `4` Alarm, `2` Notification, `1` Ringtone |
| `showSilent` | Silent | true/false (stored as 1/0) or '=expr' |
| `varSoundUri` | Sound URI | variable name (bare word) — output (output) |

#### Template

```yaml
- id: ringtone_pick
  block: RingtonePick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  ringtoneTypes:  # Ringtone types — 4=Alarm, 2=Notification, 1=Ringtone
  showSilent:  # Silent — true/false (stored as 1/0) or '=expr'
  varSoundUri:  # Sound URI — variable name (bare word) — output
```

### Screenshot

**Screenshot** — Take an image of the current screen.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/screenshot.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `displayId` | Display id (Android 11+) | text, number or '=expr' |
| `targetPath` | Destination path | file path text or '=expr' |
| `varImageFile` | Image file | variable name (bare word) — output (output) |

#### Template

```yaml
- id: screenshot
  block: Screenshot
  onComplete: <next block id>  # OK — next block after this action
  displayId:  # Display id (Android 11+) — text, number or '=expr'
  targetPath:  # Destination path — file path text or '=expr'
  varImageFile:  # Image file — variable name (bare word) — output
```

### SoundLevel

**Sound level?** — Check sound level.  
Group: Camera & sound · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/sound_level.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum sound level | text, number or '=expr' |
| `maxLevel` | Maximum sound level | text, number or '=expr' |
| `varLevel` | Current sound level (dB) | variable name (bare word) — output (output) |
| `source` | Audio source | one of: `0` Default, `1` Microphone, `2` Voice uplink, `3` Voice downlink, `4` Voice call, `5` Camcorder, `6` Voice recognition, `7` Voice communication, `8` Remote submix (Android 4.4+), `2147483647` Output mix |
| `audioDeviceId` | Audio device (Android 6+) | one of the choices (value or title) or '=expr' |

#### Template

```yaml
- id: sound_level
  block: SoundLevel
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum sound level — text, number or '=expr'
  maxLevel:  # Maximum sound level — text, number or '=expr'
  varLevel:  # Current sound level (dB) — variable name (bare word) — output
  source:  # Audio source — 0=Default, 1=Microphone, 2=Voice uplink, 3=Voice downlink, 4=Voice call, 5=Camcorder, …
  audioDeviceId:  # Audio device (Android 6+) — one of the choices (value or title) or '=expr'
```

### SoundPlay

**Sound play** — Play a sound.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/sound_play.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When completed; app default `1` |
| `stream` | Audio stream | one of: `0` Voice call, `1` System, `2` Ring, `3` Music, `4` Alarm, `5` Notification, `6` Bluetooth SCO, `7` System (enforced), `8` DTMF, `9` Text-To-Speech, `10` Accessibility (Android 8+) |
| `volume` | Volume | text, number or '=expr' |
| `focus` | Audio focus | one of: `0` None, `1` Normal, `2` Transient, `3` Transient may duck, `4` Transient exclusive (Android 4.4+) |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `uri` | Sound URI | text, number or '=expr' |
| `repeat` | Repeat | true/false (stored as 1/0) or '=expr' |
| `position` | Start position | number of seconds or '=expr' |
| `speed` | Speed (Android 6+) | text, number or '=expr' |
| `pitch` | Pitch (Android 6+) | text, number or '=expr' |

#### Template

```yaml
- id: sound_play
  block: SoundPlay
  onComplete: <next block id>  # OK — next block after this action
  continuity: 1  # Proceed — 0=Immediately, 1=When completed
  stream:  # Audio stream — 0=Voice call, 1=System, 2=Ring, 3=Music, 4=Alarm, 5=Notification, …
  volume:  # Volume — text, number or '=expr'
  focus:  # Audio focus — 0=None, 1=Normal, 2=Transient, 3=Transient may duck, 4=Transient exclusive (Android 4.4+)
  notificationChannelId:  # Notification channel — text, number or '=expr'
  uri:  # Sound URI — text, number or '=expr'
  repeat:  # Repeat — true/false (stored as 1/0) or '=expr'
  position:  # Start position — number of seconds or '=expr'
  speed:  # Speed (Android 6+) — text, number or '=expr'
  pitch:  # Pitch (Android 6+) — text, number or '=expr'
```

### SoundStop

**Sound stop** — Stop any sound playback.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/sound_stop.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `varStopPosition` | Stop position | variable name (bare word) — output (output) |

#### Template

```yaml
- id: sound_stop
  block: SoundStop
  onComplete: <next block id>  # OK — next block after this action
  varStopPosition:  # Stop position — variable name (bare word) — output
```

### SpeakPlay

**Speak** — Speak a message using text to speech.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/speak_play.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When completed; app default `1` |
| `stream` | Audio stream | one of: `0` Voice call, `1` System, `2` Ring, `3` Music, `4` Alarm, `5` Notification, `6` Bluetooth SCO, `7` System (enforced), `8` DTMF, `9` Text-To-Speech, `10` Accessibility (Android 8+) |
| `volume` | Volume | text, number or '=expr' |
| `focus` | Audio focus | one of: `0` None, `1` Normal, `2` Transient, `3` Transient may duck, `4` Transient exclusive (Android 4.4+) |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `engine` | Engine | one of the choices (value or title) or '=expr' |
| `offline` | Offline | true/false (stored as 1/0) or '=expr' |
| `language` | Language | text, number or '=expr' |
| `message` | Message | text, number or '=expr' |
| `rate` | Rate | text, number or '=expr' |

#### Template

```yaml
- id: speak_play
  block: SpeakPlay
  onComplete: <next block id>  # OK — next block after this action
  continuity: 1  # Proceed — 0=Immediately, 1=When completed
  stream:  # Audio stream — 0=Voice call, 1=System, 2=Ring, 3=Music, 4=Alarm, 5=Notification, …
  volume:  # Volume — text, number or '=expr'
  focus:  # Audio focus — 0=None, 1=Normal, 2=Transient, 3=Transient may duck, 4=Transient exclusive (Android 4.4+)
  notificationChannelId:  # Notification channel — text, number or '=expr'
  engine:  # Engine — one of the choices (value or title) or '=expr'
  offline:  # Offline — true/false (stored as 1/0) or '=expr'
  language:  # Language — text, number or '=expr'
  message:  # Message — text, number or '=expr'
  rate:  # Rate — text, number or '=expr'
```

### SpeakStop

**Speak stop** — Stop any text to speech playback.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/speak_stop.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |

#### Template

```yaml
- id: speak_stop
  block: SpeakStop
  onComplete: <next block id>  # OK — next block after this action
```

### SpeakToFile

**Speak to file** — Save a text to speech message to file.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/speak_to_file.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `engine` | Engine | one of the choices (value or title) or '=expr' |
| `offline` | Offline | true/false (stored as 1/0) or '=expr' |
| `language` | Language | text, number or '=expr' |
| `message` | Message | text, number or '=expr' |
| `rate` | Rate | text, number or '=expr' |
| `targetPath` | Destination path | file path text or '=expr' |
| `varAudioFile` | Audio file | variable name (bare word) — output (output) |

#### Template

```yaml
- id: speak_to_file
  block: SpeakToFile
  onComplete: <next block id>  # OK — next block after this action
  engine:  # Engine — one of the choices (value or title) or '=expr'
  offline:  # Offline — true/false (stored as 1/0) or '=expr'
  language:  # Language — text, number or '=expr'
  message:  # Message — text, number or '=expr'
  rate:  # Rate — text, number or '=expr'
  targetPath:  # Destination path — file path text or '=expr'
  varAudioFile:  # Audio file — variable name (bare word) — output
```

### SpeakerphoneOn

**Speakerphone on?** — Check if speakerphone on.  
Group: Camera & sound · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/speakerphone_on.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed (Android 10+); app default `0` |

#### Template

```yaml
- id: speakerphone_on
  block: SpeakerphoneOn
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 0  # Proceed — 0=Immediately, 1=When changed (Android 10+)
```

### SpeakerphoneSetState

**Speakerphone set state** — Turn on or off speakerphone.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/speakerphone_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Speakerphone | one of: `1` On, `0` Off |

#### Template

```yaml
- id: speakerphone_set_state
  block: SpeakerphoneSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # Speakerphone — 1=On, 0=Off
```

### SpeechRecognition

**Speech recognition** — Record your speech and transcribe the spoken words into text.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/speech_recognition.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `offline` | Offline | true/false (stored as 1/0) or '=expr' |
| `language` | Language | text, number or '=expr' |
| `model` | Language model | one of: `free_form` Free form, `web_search` Web search |
| `formatting` | Formatting (Android 13+) | true/false (stored as 1/0) or '=expr' |
| `silenceDuration` | Maximum silence duration | number of seconds or '=expr' |
| `varSpokenTexts` | Array of spoken texts | variable name (bare word) — output (output) |
| `varConfidenceScores` | Array of confidence scores | variable name (bare word) — output (output) |

#### Template

```yaml
- id: speech_recognition
  block: SpeechRecognition
  onComplete: <next block id>  # OK — next block after this action
  offline:  # Offline — true/false (stored as 1/0) or '=expr'
  language:  # Language — text, number or '=expr'
  model:  # Language model — free_form=Free form, web_search=Web search
  formatting:  # Formatting (Android 13+) — true/false (stored as 1/0) or '=expr'
  silenceDuration:  # Maximum silence duration — number of seconds or '=expr'
  varSpokenTexts:  # Array of spoken texts — variable name (bare word) — output
  varConfidenceScores:  # Array of confidence scores — variable name (bare word) — output
```

### TakePicture

**Take picture** — Take picture without user interaction.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/take_picture.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `cameraId` | Camera | one of the choices (value or title) or '=expr' |
| `pictureSize` | Picture size | one of the choices (value or title) or '=expr' |
| `quality` | JPEG quality | text, number or '=expr' |
| `rotation` | Rotation | text, number or '=expr' |
| `zoom` | Zoom | text, number or '=expr' |
| `flashMode` | Flash mode | one of: `auto` Auto, `off` Off, `on` On, `red-eye` Red-eye reduction, `torch` Torch |
| `focusMode` | Focus mode | one of: `auto` Auto, `continuous-picture` Continuous picture, `continuous-video` Continuous video, `edof` Extended depth of field, `fixed` Fixed, `infinity` Infinity, `macro` Macro |
| `sceneMode` | Scene mode | one of: `auto` Auto, `action` Action, `barcode` Barcode, `beach` Beach, `candlelight` Candlelight, `fireworks` Fireworks, `hdr` HDR, `landscape` Landscape, `night` Night, `night-portrait` Night portrait, `party` Party, `portrait` Portrait, `snow` Snow, `sports` Sports, `steadyphoto` Steadyphoto, `sunset` Sunset, `theatre` Theater |
| `whiteBalance` | White balance | one of: `auto` Auto, `cloudy-daylight` Cloudy daylight, `daylight` Daylight, `fluorescent` Fluorescent, `incandescent` Incandescent, `shade` Shade, `twilight` Twilight, `warm-fluorescent` Warm fluorescent |
| `colorEffect` | Color effect | one of: `none` None, `aqua` Aqua, `blackboard` Blackboard, `mono` Mono, `negative` Negative, `posterize` Posterize, `sepia` Sepia, `solarize` Solarize, `whiteboard` Whiteboard |
| `shutterDelay` | Shutter delay | number of seconds or '=expr' |
| `exifLatitude` | Exif latitude | text, number or '=expr' |
| `exifLongitude` | Exif longitude | text, number or '=expr' |
| `quiet` | Quiet (Android 4.2+) | true/false (stored as 1/0) or '=expr' |
| `targetPath` | Destination path | file path text or '=expr' |
| `varImageFile` | Image file | variable name (bare word) — output (output) |

#### Template

```yaml
- id: take_picture
  block: TakePicture
  onComplete: <next block id>  # OK — next block after this action
  cameraId:  # Camera — one of the choices (value or title) or '=expr'
  pictureSize:  # Picture size — one of the choices (value or title) or '=expr'
  quality:  # JPEG quality — text, number or '=expr'
  rotation:  # Rotation — text, number or '=expr'
  zoom:  # Zoom — text, number or '=expr'
  flashMode:  # Flash mode — auto=Auto, off=Off, on=On, red-eye=Red-eye reduction, torch=Torch
  focusMode:  # Focus mode — auto=Auto, continuous-picture=Continuous picture, continuous-video=Continuous video, edof=Extended depth of field, fixed=Fixed, infinity=Infinity, …
  sceneMode:  # Scene mode — auto=Auto, action=Action, barcode=Barcode, beach=Beach, candlelight=Candlelight, fireworks=Fireworks, …
  whiteBalance:  # White balance — auto=Auto, cloudy-daylight=Cloudy daylight, daylight=Daylight, fluorescent=Fluorescent, incandescent=Incandescent, shade=Shade, …
  colorEffect:  # Color effect — none=None, aqua=Aqua, blackboard=Blackboard, mono=Mono, negative=Negative, posterize=Posterize, …
  shutterDelay:  # Shutter delay — number of seconds or '=expr'
  exifLatitude:  # Exif latitude — text, number or '=expr'
  exifLongitude:  # Exif longitude — text, number or '=expr'
  quiet:  # Quiet (Android 4.2+) — true/false (stored as 1/0) or '=expr'
  targetPath:  # Destination path — file path text or '=expr'
  varImageFile:  # Image file — variable name (bare word) — output
```

### TextRecognition

**Text recognition** — Recognize text in an image, OCR.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/text_recognition.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `uri` | Image URI | text, number or '=expr' |
| `language` | Language hint | text, number or '=expr' |
| `varTextBlocks` | Array of texts | variable name (bare word) — output (output) |
| `varConfidenceScores` | Array of confidence scores | variable name (bare word) — output (output) |
| `varRecognizedLanguages` | Array of recognized languages | variable name (bare word) — output (output) |
| `varBoundingBoxes` | Array of bounding boxes | variable name (bare word) — output (output) |

#### Template

```yaml
- id: text_recognition
  block: TextRecognition
  onComplete: <next block id>  # OK — next block after this action
  uri:  # Image URI — text, number or '=expr'
  language:  # Language hint — text, number or '=expr'
  varTextBlocks:  # Array of texts — variable name (bare word) — output
  varConfidenceScores:  # Array of confidence scores — variable name (bare word) — output
  varRecognizedLanguages:  # Array of recognized languages — variable name (bare word) — output
  varBoundingBoxes:  # Array of bounding boxes — variable name (bare word) — output
```

### TonePlay

**Tone play** — Play a tone.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/tone_play.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When completed; app default `0` |
| `stream` | Audio stream | one of: `0` Voice call, `1` System, `2` Ring, `3` Music, `4` Alarm, `5` Notification, `6` Bluetooth SCO, `7` System (enforced), `8` DTMF, `9` Text-To-Speech, `10` Accessibility (Android 8+) |
| `volume` | Volume | text, number or '=expr' |
| `tone` | Tone | one of: `97` CDMA abbr alert, `37` CDMA abbr intercept, `39` CDMA abbr reorder, `87` CDMA alert auto-redial lite, `93` CDMA alert call guard, `91` CDMA alert in-call lite, `86` CDMA alert network lite, `42` CDMA answer, `95` CDMA call drop lite, `46` CDMA call signal ISDN intergroup, `45` CDMA call signal ISDN normal, `48` CDMA call signal ISDN PAT3, `50` CDMA call signal ISDN PAT5, `51` CDMA call signal ISDN PAT6, `52` CDMA call signal ISDN PAT7, `49` CDMA call signal ISDN ping ring, `47` CDMA call signal ISDN SP PRI, `41` CDMA confirm, `34` CDMA dial lite, `92` CDMA emergency ringback, `53` CDMA high L, `71` CDMA high PBX, `80` CDMA high PBX SLS, `74` CDMA high PBX SS, `77` CDMA high PBX SSL, `83` CDMA high PBX S X4, `65` CDMA high SLS, `56` CDMA high SS, `59` CDMA high SSL, `62` CDMA high SS2, `68` CDMA high S X4, `36` CDMA intercept, `89` CDMA keypad volume key lite, `55` CDMA low L, `73` CDMA low PBX L, `82` CDMA low PBX SLS, `76` CDMA low PBX SS, `79` CDMA low PBX SSL, `85` CDMA low PBX S X4, `67` CDMA low SLS, `58` CDMA low SS, `61` CDMA low SSL, `64` CDMA low SS 2, `70` CDMA low S X4, `54` CDMA medium L, `72` CDMA medium PBX L, `81` CDMA medium PBX SLS, `75` CDMA medium PBX SS, `78` CDMA medium PBX SSL, `84` CDMA medium PBX S X4, `66` CDMA medium SLS, `57` CDMA medium SS, `60` CDMA medium SSL, `63` CDMA medium SS 2, `69` CDMA medium S X4, `40` CDMA network busy, `96` CDMA network busy one-shot, `43` CDMA network call waiting, `35` CDMA network USA ringback, `88` CDMA one min beep, `44` CDMA PIP, `90` CDMA press-hold key lite, `38` CDMA reorder, `98` CDMA signal off, `94` CDMA solf-error lite, `0` DTMF key 0, `1` DTMF key 1, `2` DTMF key 2, `3` DTMF key 3, `4` DTMF key 4, `5` DTMF key 5, `6` DTMF key 6, `7` DTMF key 7, `8` DTMF key 8, `9` DTMF key 9, `12` DTMF key A, `13` DTMF key B, `14` DTMF key C, `15` DTMF key D, `11` DTMF key #, `10` DTMF key *, `25` Proprietary: positive acknowledgement, `24` Proprietary tone: general beep, `28` Proprietary: general double beep, `26` Proprietary: negative acknowledgement, `27` Proprietary: prompt, `17` Call supervisory: busy, `22` Call supervisory: call waiting, `32` Call supervisory: confirm, `18` Call supervisory: congestion, `31` Call supervisory: abbreviated congestion, `16` Call supervisory: dial, `21` Call supervisory: error/special info, `29` Call supervisory: intercept, `30` Call supervisory: abbreviated intercept, `33` Call supervisory: PIP, `19` Call supervisory: radio path acknowledgment, `20` Call supervisory: radio path not available, `23` Call supervisory: ring |
| `duration` | Duration | number of seconds or '=expr' |

#### Template

```yaml
- id: tone_play
  block: TonePlay
  onComplete: <next block id>  # OK — next block after this action
  continuity: 0  # Proceed — 0=Immediately, 1=When completed
  stream:  # Audio stream — 0=Voice call, 1=System, 2=Ring, 3=Music, 4=Alarm, 5=Notification, …
  volume:  # Volume — text, number or '=expr'
  tone:  # Tone — 97=CDMA abbr alert, 37=CDMA abbr intercept, 39=CDMA abbr reorder, 87=CDMA alert auto-redial lite, 93=CDMA alert call guard, 91=CDMA alert in-call lite, …
  duration:  # Duration — number of seconds or '=expr'
```

### ToneStop

**Tone stop** — Stop any tone playback.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/tone_stop.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |

#### Template

```yaml
- id: tone_stop
  block: ToneStop
  onComplete: <next block id>  # OK — next block after this action
```

### VibrateStart

**Vibrate** — Use the vibrator on the device.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/vibrate_start.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `pattern` | Vibration pattern | one of: `0` Gentle, `1` Medium, `2` Strong, `3` Error, `4` Count down, `5` Waiting, `6` Heartbeat, `7` SOS, `8` Shave, `9` Agent, `10` Mario, `11` Vader, `12` Fantasy, `13` Turtle, `14` Kombat, `15` Voltron |
| `repeat` | Repeat | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: vibrate_start
  block: VibrateStart
  onComplete: <next block id>  # OK — next block after this action
  pattern:  # Vibration pattern — 0=Gentle, 1=Medium, 2=Strong, 3=Error, 4=Count down, 5=Waiting, …
  repeat:  # Repeat — true/false (stored as 1/0) or '=expr'
```

### VibrateStop

**Vibrate stop** — Stop ongoing vibrate.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/vibrate_stop.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |

#### Template

```yaml
- id: vibrate_stop
  block: VibrateStop
  onComplete: <next block id>  # OK — next block after this action
```

### VideoRecordStart

**Video record** — Start recording video.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/video_record_start.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When completed; app default `1` |
| `cameraId` | Camera | one of the choices (value or title) or '=expr' |
| `audioSource` | Audio source | one of: `-1` None, `0` Default, `1` Microphone, `2` Voice uplink, `3` Voice downlink, `4` Voice call, `5` Camcorder, `6` Voice recognition, `7` Voice communication, `8` Remote submix (Android 4.4+) |
| `audioFocus` | Audio focus | one of: `0` None, `1` Normal, `2` Transient, `3` Transient may duck, `4` Transient exclusive (Android 4.4+) |
| `profile` | Camcorder profile | one of: `0` Low, `1` High, `2` QCIF, `3` CIF, `4` 480p, `5` 720p, `6` 1080p, `7` QVGA (Android 4.0.3+), `8` 2160p (Android 5+), `9` VGA (Android 11+), `10` DCI 4K (Android 11+), `11` QHD (Android 11+), `12` 2K (Android 11+), `13` 8K UHD (Android 12+), `1000` Time-lapse Low, `1001` Time-lapse High, `1002` Time-lapse QCIF, `1003` Time-lapse CIF, `1004` Time-lapse 480p, `1005` Time-lapse 720p, `1006` Time-lapse 1080p, `1007` Time-lapse QVGA (Android 4.0.3+), `1008` Time-lapse 2160p (Android 5+), `1009` Time-lapse VGA (Android 11+), `1010` Time-lapse DCI 4K (Android 11+), `1011` Time-lapse QHD (Android 11+), `1012` Time-lapse 2K (Android 11+), `1013` Time-lapse 8K UHD (Android 12+) |
| `rotation` | Rotation | text, number or '=expr' |
| `zoom` | Zoom | text, number or '=expr' |
| `flashMode` | Flash mode | one of: `auto` Auto, `off` Off, `on` On, `red-eye` Red-eye reduction, `torch` Torch |
| `focusMode` | Focus mode | one of: `auto` Auto, `continuous-picture` Continuous picture, `continuous-video` Continuous video, `edof` Extended depth of field, `fixed` Fixed, `infinity` Infinity, `macro` Macro |
| `sceneMode` | Scene mode | one of: `auto` Auto, `action` Action, `barcode` Barcode, `beach` Beach, `candlelight` Candlelight, `fireworks` Fireworks, `hdr` HDR, `landscape` Landscape, `night` Night, `night-portrait` Night portrait, `party` Party, `portrait` Portrait, `snow` Snow, `sports` Sports, `steadyphoto` Steadyphoto, `sunset` Sunset, `theatre` Theater |
| `whiteBalance` | White balance | one of: `auto` Auto, `cloudy-daylight` Cloudy daylight, `daylight` Daylight, `fluorescent` Fluorescent, `incandescent` Incandescent, `shade` Shade, `twilight` Twilight, `warm-fluorescent` Warm fluorescent |
| `colorEffect` | Color effect | one of: `none` None, `aqua` Aqua, `blackboard` Blackboard, `mono` Mono, `negative` Negative, `posterize` Posterize, `sepia` Sepia, `solarize` Solarize, `whiteboard` Whiteboard |
| `stabilization` | Stabilization | true/false (stored as 1/0) or '=expr' |
| `maxDuration` | Maximum duration | number of seconds or '=expr' |
| `maxFileSize` | Maximum file size | text, number or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `quiet` | Quiet (Android 4.2+) | true/false (stored as 1/0) or '=expr' |
| `targetPath` | Destination path | file path text or '=expr' |
| `varVideoFile` | Video file | variable name (bare word) — output (output) |

#### Template

```yaml
- id: video_record_start
  block: VideoRecordStart
  onComplete: <next block id>  # OK — next block after this action
  continuity: 1  # Proceed — 0=Immediately, 1=When completed
  cameraId:  # Camera — one of the choices (value or title) or '=expr'
  audioSource:  # Audio source — -1=None, 0=Default, 1=Microphone, 2=Voice uplink, 3=Voice downlink, 4=Voice call, …
  audioFocus:  # Audio focus — 0=None, 1=Normal, 2=Transient, 3=Transient may duck, 4=Transient exclusive (Android 4.4+)
  profile:  # Camcorder profile — 0=Low, 1=High, 2=QCIF, 3=CIF, 4=480p, 5=720p, …
  rotation:  # Rotation — text, number or '=expr'
  zoom:  # Zoom — text, number or '=expr'
  flashMode:  # Flash mode — auto=Auto, off=Off, on=On, red-eye=Red-eye reduction, torch=Torch
  focusMode:  # Focus mode — auto=Auto, continuous-picture=Continuous picture, continuous-video=Continuous video, edof=Extended depth of field, fixed=Fixed, infinity=Infinity, …
  sceneMode:  # Scene mode — auto=Auto, action=Action, barcode=Barcode, beach=Beach, candlelight=Candlelight, fireworks=Fireworks, …
  whiteBalance:  # White balance — auto=Auto, cloudy-daylight=Cloudy daylight, daylight=Daylight, fluorescent=Fluorescent, incandescent=Incandescent, shade=Shade, …
  colorEffect:  # Color effect — none=None, aqua=Aqua, blackboard=Blackboard, mono=Mono, negative=Negative, posterize=Posterize, …
  stabilization:  # Stabilization — true/false (stored as 1/0) or '=expr'
  maxDuration:  # Maximum duration — number of seconds or '=expr'
  maxFileSize:  # Maximum file size — text, number or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  quiet:  # Quiet (Android 4.2+) — true/false (stored as 1/0) or '=expr'
  targetPath:  # Destination path — file path text or '=expr'
  varVideoFile:  # Video file — variable name (bare word) — output
```

### VideoRecordStop

**Video record stop** — Stop ongoing video recording.  
Group: Camera & sound · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/video_record_stop.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |

#### Template

```yaml
- id: video_record_stop
  block: VideoRecordStop
  onComplete: <next block id>  # OK — next block after this action
```

## Location

### Geocoding

**Geocoding?** — Find coordinates from a location name.  
Group: Location · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/geocoding.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `locationName` | Location name | text, number or '=expr' |
| `language` | Language | text, number or '=expr' |
| `varDecodedLatitude` | Decoded latitude | variable name (bare word) — output (output) |
| `varDecodedLongitude` | Decoded longitude | variable name (bare word) — output (output) |

#### Template

```yaml
- id: geocoding
  block: Geocoding
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  locationName:  # Location name — text, number or '=expr'
  language:  # Language — text, number or '=expr'
  varDecodedLatitude:  # Decoded latitude — variable name (bare word) — output
  varDecodedLongitude:  # Decoded longitude — variable name (bare word) — output
```

### GeocodingReverse

**Geocoding reverse?** — Find location name from coordinates.  
Group: Location · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/geocoding_reverse.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `latitude` | Latitude | text, number or '=expr' |
| `longitude` | Longitude | text, number or '=expr' |
| `language` | Language | text, number or '=expr' |
| `varLocationName` | Location name | variable name (bare word) — output (output) |
| `varAddressLines` | Array of address lines | variable name (bare word) — output (output) |
| `varFeatureName` | Feature name | variable name (bare word) — output (output) |
| `varThoroughfare` | Thoroughfare name | variable name (bare word) — output (output) |
| `varSubThoroughfare` | Sub-thoroughfare name | variable name (bare word) — output (output) |
| `varLocality` | Locality name | variable name (bare word) — output (output) |
| `varSubLocality` | Sub-locality name | variable name (bare word) — output (output) |
| `varAdminArea` | Administrative area name | variable name (bare word) — output (output) |
| `varSubAdminArea` | Sub-administrative area name | variable name (bare word) — output (output) |
| `varPostalCode` | Postal code | variable name (bare word) — output (output) |
| `varCountryName` | Country name | variable name (bare word) — output (output) |
| `varCountryCode` | Country code | variable name (bare word) — output (output) |

#### Template

```yaml
- id: geocoding_reverse
  block: GeocodingReverse
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  latitude:  # Latitude — text, number or '=expr'
  longitude:  # Longitude — text, number or '=expr'
  language:  # Language — text, number or '=expr'
  varLocationName:  # Location name — variable name (bare word) — output
  varAddressLines:  # Array of address lines — variable name (bare word) — output
  varFeatureName:  # Feature name — variable name (bare word) — output
  varThoroughfare:  # Thoroughfare name — variable name (bare word) — output
  varSubThoroughfare:  # Sub-thoroughfare name — variable name (bare word) — output
  varLocality:  # Locality name — variable name (bare word) — output
  varSubLocality:  # Sub-locality name — variable name (bare word) — output
  varAdminArea:  # Administrative area name — variable name (bare word) — output
  varSubAdminArea:  # Sub-administrative area name — variable name (bare word) — output
  varPostalCode:  # Postal code — variable name (bare word) — output
  varCountryName:  # Country name — variable name (bare word) — output
  varCountryCode:  # Country code — variable name (bare word) — output
```

### LocationAt

**Location at?** — Check location.  
Group: Location · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/location_at.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `latitude` | Latitude | text, number or '=expr' |
| `longitude` | Longitude | text, number or '=expr' |
| `radius` | Radius | text, number or '=expr' |
| `responsiveness` | Responsiveness | number of seconds or '=expr' |

#### Template

```yaml
- id: location_at
  block: LocationAt
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  latitude:  # Latitude — text, number or '=expr'
  longitude:  # Longitude — text, number or '=expr'
  radius:  # Radius — text, number or '=expr'
  responsiveness:  # Responsiveness — number of seconds or '=expr'
```

### LocationGet

**Location get** — Get location.  
Group: Location · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/location_get.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Maybe immediately, `1` When change; app default `0` |
| `provider` | Location provider | one of: `balanced` Balanced, `gps` GPS, `high-accuracy` High accuracy, `low-power` Low power, `network` Network, `no-power` No power, `passive` Passive |
| `maxFixAge` | Maximum fix age | number of seconds or '=expr' |
| `minDistance` | Minimum distance | text, number or '=expr' |
| `varFixLatitude` | Location fix latitude | variable name (bare word) — output (output) |
| `varFixLongitude` | Location fix longitude | variable name (bare word) — output (output) |
| `varFixAltitude` | Location fix altitude (m) | variable name (bare word) — output (output) |
| `varFixBearing` | Location fix bearing (°) | variable name (bare word) — output (output) |
| `varFixSpeed` | Location fix speed (m/s) | variable name (bare word) — output (output) |
| `varFixAccuracy` | Location fix accuracy (m) | variable name (bare word) — output (output) |
| `varFixFlags` | Location fix flags | variable name (bare word) — output (output) |
| `varFixTimestamp` | Location fix timestamp | variable name (bare word) — output (output) |
| `varFixProvider` | Location fix provider | variable name (bare word) — output (output) |

#### Template

```yaml
- id: location_get
  block: LocationGet
  onComplete: <next block id>  # OK — next block after this action
  continuity: 0  # Proceed — 0=Maybe immediately, 1=When change
  provider:  # Location provider — balanced=Balanced, gps=GPS, high-accuracy=High accuracy, low-power=Low power, network=Network, no-power=No power, …
  maxFixAge:  # Maximum fix age — number of seconds or '=expr'
  minDistance:  # Minimum distance — text, number or '=expr'
  varFixLatitude:  # Location fix latitude — variable name (bare word) — output
  varFixLongitude:  # Location fix longitude — variable name (bare word) — output
  varFixAltitude:  # Location fix altitude (m) — variable name (bare word) — output
  varFixBearing:  # Location fix bearing (°) — variable name (bare word) — output
  varFixSpeed:  # Location fix speed (m/s) — variable name (bare word) — output
  varFixAccuracy:  # Location fix accuracy (m) — variable name (bare word) — output
  varFixFlags:  # Location fix flags — variable name (bare word) — output
  varFixTimestamp:  # Location fix timestamp — variable name (bare word) — output
  varFixProvider:  # Location fix provider — variable name (bare word) — output
```

### LocationMock

**Location mock** — Mock a location fix update.  
Group: Location · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/location_mock.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `provider` | Location provider | one of: `balanced` Balanced, `gps` GPS, `high-accuracy` High accuracy, `low-power` Low power, `network` Network, `no-power` No power, `passive` Passive |
| `latitude` | Latitude | text, number or '=expr' |
| `longitude` | Longitude | text, number or '=expr' |

#### Template

```yaml
- id: location_mock
  block: LocationMock
  onComplete: <next block id>  # OK — next block after this action
  provider:  # Location provider — balanced=Balanced, gps=GPS, high-accuracy=High accuracy, low-power=Low power, network=Network, no-power=No power, …
  latitude:  # Latitude — text, number or '=expr'
  longitude:  # Longitude — text, number or '=expr'
```

### LocationPick

**Location pick?** — Let user pick a location on a map.  
Group: Location · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/location_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `initialLatitude` | Initial latitude | text, number or '=expr' |
| `initialLongitude` | Initial longitude | text, number or '=expr' |
| `defaultRadius` | Default radius | text, number or '=expr' |
| `radiusSelection` | Radius selection | true/false (stored as 1/0) or '=expr' |
| `varPickedLatitude` | Picked latitude | variable name (bare word) — output (output) |
| `varPickedLongitude` | Picked longitude | variable name (bare word) — output (output) |
| `varPickedRadius` | Picked radius (meters) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: location_pick
  block: LocationPick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  initialLatitude:  # Initial latitude — text, number or '=expr'
  initialLongitude:  # Initial longitude — text, number or '=expr'
  defaultRadius:  # Default radius — text, number or '=expr'
  radiusSelection:  # Radius selection — true/false (stored as 1/0) or '=expr'
  varPickedLatitude:  # Picked latitude — variable name (bare word) — output
  varPickedLongitude:  # Picked longitude — variable name (bare word) — output
  varPickedRadius:  # Picked radius (meters) — variable name (bare word) — output
```

### LocationProviderEnabled

**Location provider enabled?** — Check if location provider (GPS) is enabled.  
Group: Location · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/location_provider_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `provider` | Location provider (Android 8-) | one of: `gps` GPS, `network` Network |

#### Template

```yaml
- id: location_provider_enabled
  block: LocationProviderEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  provider:  # Location provider (Android 8-) — gps=GPS, network=Network
```

### LocationProviderSetState

**Location provider set state** — Enable or disable a location provider (GPS).  
Group: Location · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/location_provider_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | State | one of: `1` On, `0` Off |
| `provider` | Location provider (Android 8-) | one of: `gps` GPS, `network` Network |

#### Template

```yaml
- id: location_provider_set_state
  block: LocationProviderSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # State — 1=On, 0=Off
  provider:  # Location provider (Android 8-) — gps=GPS, network=Network
```

### LocationShow

**Location show** — Show a location in the default map app.  
Group: Location · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/location_show.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `latitude` | Latitude | text, number or '=expr' |
| `longitude` | Longitude | text, number or '=expr' |
| `locationName` | Location name | text, number or '=expr' |
| `zoom` | Zoom level | text, number or '=expr' |
| `label` | Marker label | text, number or '=expr' |

#### Template

```yaml
- id: location_show
  block: LocationShow
  onComplete: <next block id>  # OK — next block after this action
  latitude:  # Latitude — text, number or '=expr'
  longitude:  # Longitude — text, number or '=expr'
  locationName:  # Location name — text, number or '=expr'
  zoom:  # Zoom level — text, number or '=expr'
  label:  # Marker label — text, number or '=expr'
```

### Weather

**Weather** — Get current or forecasted weather.  
Group: Location · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/weather.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `latitude` | Latitude | text, number or '=expr' |
| `longitude` | Longitude | text, number or '=expr' |
| `advance` | Forecast advance | number of seconds or '=expr' |
| `period` | Forecast period | one of: `3600` Hourly, `86400` Daily |
| `varForecastTime` | Forecast timestamp | variable name (bare word) — output (output) |
| `varTemperature` | Temperature (°C) | variable name (bare word) — output (output) |
| `varHumidity` | Humidity (%) | variable name (bare word) — output (output) |
| `varPressure` | Atmospheric pressure (hPa) | variable name (bare word) — output (output) |
| `varCloudiness` | Cloudiness (%) | variable name (bare word) — output (output) |
| `varWindSpeed` | Wind speed (m/s) | variable name (bare word) — output (output) |
| `varWindDirection` | Wind direction (°) | variable name (bare word) — output (output) |
| `varRain` | Rain volume (mm/h) | variable name (bare word) — output (output) |
| `varSnow` | Snow volume (mm/h) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: weather
  block: Weather
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  latitude:  # Latitude — text, number or '=expr'
  longitude:  # Longitude — text, number or '=expr'
  advance:  # Forecast advance — number of seconds or '=expr'
  period:  # Forecast period — 3600=Hourly, 86400=Daily
  varForecastTime:  # Forecast timestamp — variable name (bare word) — output
  varTemperature:  # Temperature (°C) — variable name (bare word) — output
  varHumidity:  # Humidity (%) — variable name (bare word) — output
  varPressure:  # Atmospheric pressure (hPa) — variable name (bare word) — output
  varCloudiness:  # Cloudiness (%) — variable name (bare word) — output
  varWindSpeed:  # Wind speed (m/s) — variable name (bare word) — output
  varWindDirection:  # Wind direction (°) — variable name (bare word) — output
  varRain:  # Rain volume (mm/h) — variable name (bare word) — output
  varSnow:  # Snow volume (mm/h) — variable name (bare word) — output
```

## Sensor

### AmbientLight

**Ambient light?** — Check ambient light.  
Group: Sensor · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/ambient_light.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum level | text, number or '=expr' |
| `maxLevel` | Maximum level | text, number or '=expr' |
| `varLevel` | Current level | variable name (bare word) — output (output) |

#### Template

```yaml
- id: ambient_light
  block: AmbientLight
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum level — text, number or '=expr'
  maxLevel:  # Maximum level — text, number or '=expr'
  varLevel:  # Current level — variable name (bare word) — output
```

### AmbientTemperature

**Ambient temperature?** — Check ambient temperature.  
Group: Sensor · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/ambient_temperature.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum temperature | text, number or '=expr' |
| `maxLevel` | Maximum temperature | text, number or '=expr' |
| `varLevel` | Current temperature | variable name (bare word) — output (output) |

#### Template

```yaml
- id: ambient_temperature
  block: AmbientTemperature
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum temperature — text, number or '=expr'
  maxLevel:  # Maximum temperature — text, number or '=expr'
  varLevel:  # Current temperature — variable name (bare word) — output
```

### AtmosphericPressure

**Atmospheric pressure?** — Check atmospheric pressure.  
Group: Sensor · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/atmospheric_pressure.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum pressure | text, number or '=expr' |
| `maxLevel` | Maximum pressure | text, number or '=expr' |
| `varLevel` | Current pressure | variable name (bare word) — output (output) |

#### Template

```yaml
- id: atmospheric_pressure
  block: AtmosphericPressure
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum pressure — text, number or '=expr'
  maxLevel:  # Maximum pressure — text, number or '=expr'
  varLevel:  # Current pressure — variable name (bare word) — output
```

### DeviceAcceleration

**Device acceleration?** — Check device acceleration.  
Group: Sensor · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/device_acceleration.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum acceleration | text, number or '=expr' |
| `maxLevel` | Maximum acceleration | text, number or '=expr' |
| `varLevel` | Current acceleration (m/s²) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: device_acceleration
  block: DeviceAcceleration
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum acceleration — text, number or '=expr'
  maxLevel:  # Maximum acceleration — text, number or '=expr'
  varLevel:  # Current acceleration (m/s²) — variable name (bare word) — output
```

### DeviceOrientation

**Device orientation?** — Check device orientation.  
Group: Sensor · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/device_orientation.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `targetAzimuth` | Azimuth | text, number or '=expr' |
| `targetPitch` | Pitch | text, number or '=expr' |
| `targetRoll` | Roll | text, number or '=expr' |
| `tolerance` | Tolerance | text, number or '=expr' |
| `varCurrentAzimuth` | Current azimuth | variable name (bare word) — output (output) |
| `varCurrentPitch` | Current pitch | variable name (bare word) — output (output) |
| `varCurrentRoll` | Current roll | variable name (bare word) — output (output) |

#### Template

```yaml
- id: device_orientation
  block: DeviceOrientation
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  targetAzimuth:  # Azimuth — text, number or '=expr'
  targetPitch:  # Pitch — text, number or '=expr'
  targetRoll:  # Roll — text, number or '=expr'
  tolerance:  # Tolerance — text, number or '=expr'
  varCurrentAzimuth:  # Current azimuth — variable name (bare word) — output
  varCurrentPitch:  # Current pitch — variable name (bare word) — output
  varCurrentRoll:  # Current roll — variable name (bare word) — output
```

### HeartRate

**Heart rate?** — Check heart rate.  
Group: Sensor · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/heart_rate.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum rate | text, number or '=expr' |
| `maxLevel` | Maximum rate | text, number or '=expr' |
| `varLevel` | Current rate | variable name (bare word) — output (output) |

#### Template

```yaml
- id: heart_rate
  block: HeartRate
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum rate — text, number or '=expr'
  maxLevel:  # Maximum rate — text, number or '=expr'
  varLevel:  # Current rate — variable name (bare word) — output
```

### HingeAngle

**Device hinge angle?** — Check hinge angle of foldable device.  
Group: Sensor · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/hinge_angle.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum angle | text, number or '=expr' |
| `maxLevel` | Maximum angle | text, number or '=expr' |
| `varLevel` | Current angle | variable name (bare word) — output (output) |

#### Template

```yaml
- id: hinge_angle
  block: HingeAngle
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum angle — text, number or '=expr'
  maxLevel:  # Maximum angle — text, number or '=expr'
  varLevel:  # Current angle — variable name (bare word) — output
```

### MagneticFieldStrength

**Magnetic field strength?** — Check magnetic field strength.  
Group: Sensor · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/magnetic_field_strength.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum field strength | text, number or '=expr' |
| `maxLevel` | Maximum field strength | text, number or '=expr' |
| `varLevel` | Current field strength | variable name (bare word) — output (output) |

#### Template

```yaml
- id: magnetic_field_strength
  block: MagneticFieldStrength
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum field strength — text, number or '=expr'
  maxLevel:  # Maximum field strength — text, number or '=expr'
  varLevel:  # Current field strength — variable name (bare word) — output
```

### MotionGesture

**Motion gesture** — Await a device motion gesture, like a shake.  
Group: Sensor · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/motion_gesture.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `gesture` |  | any |
| `name` | Gesture name | text |

#### Template

```yaml
- id: motion_gesture
  block: MotionGesture
  onComplete: <next block id>  # OK — next block after this action
  gesture:  #  — any
  name:  # Gesture name — text
```

### Pedometer

**Pedometer** — Await footsteps.  
Group: Sensor · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/pedometer.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When steps taken, `2` When standstill; app default `1` |
| `minSteps` | Minimum steps | text, number or '=expr' |
| `stillDuration` | Minimum standstill duration | number of seconds or '=expr' |
| `varStepCount` | Number of steps taken | variable name (bare word) — output (output) |
| `varLastStepTime` | Last step (timestamp) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: pedometer
  block: Pedometer
  onComplete: <next block id>  # OK — next block after this action
  continuity: 1  # Proceed — 0=Immediately, 1=When steps taken, 2=When standstill
  minSteps:  # Minimum steps — text, number or '=expr'
  stillDuration:  # Minimum standstill duration — number of seconds or '=expr'
  varStepCount:  # Number of steps taken — variable name (bare word) — output
  varLastStepTime:  # Last step (timestamp) — variable name (bare word) — output
```

### PhysicalActivity

**Physical activity** — Detect physical activity, e.g. walking, running, biking, driving.  
Group: Sensor · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/physical_activity.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `activities` | Activities | one of: `0x1` In vehicle, `0x2` On bicycle, `0x4` On foot, `0x8` Still, `0x10` Unknown, `0x20` Tilting, `0x80` Walking, `0x100` Running |
| `minConfidence` | Minimum confidence | text, number or '=expr' |
| `interval` | Detection interval | number of seconds or '=expr' |
| `varCurrentActivity` | Current activity | variable name (bare word) — output (output) |
| `varConfidence` | Confidence (%) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: physical_activity
  block: PhysicalActivity
  onComplete: <next block id>  # OK — next block after this action
  activities:  # Activities — 0x1=In vehicle, 0x2=On bicycle, 0x4=On foot, 0x8=Still, 0x10=Unknown, 0x20=Tilting, …
  minConfidence:  # Minimum confidence — text, number or '=expr'
  interval:  # Detection interval — number of seconds or '=expr'
  varCurrentActivity:  # Current activity — variable name (bare word) — output
  varConfidence:  # Confidence (%) — variable name (bare word) — output
```

### Proximity

**Proximity distance?** — Check distance to device.  
Group: Sensor · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/proximity.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum distance | text, number or '=expr' |
| `maxLevel` | Maximum distance | text, number or '=expr' |
| `varLevel` | Current distance | variable name (bare word) — output (output) |

#### Template

```yaml
- id: proximity
  block: Proximity
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum distance — text, number or '=expr'
  maxLevel:  # Maximum distance — text, number or '=expr'
  varLevel:  # Current distance — variable name (bare word) — output
```

### RelativeHumidity

**Relative humidity?** — Check relative humidity.  
Group: Sensor · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/relative_humidity.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum level | text, number or '=expr' |
| `maxLevel` | Maximum level | text, number or '=expr' |
| `varLevel` | Current level | variable name (bare word) — output (output) |

#### Template

```yaml
- id: relative_humidity
  block: RelativeHumidity
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum level — text, number or '=expr'
  maxLevel:  # Maximum level — text, number or '=expr'
  varLevel:  # Current level — variable name (bare word) — output
```

### SignificantDeviceMotion

**Significant device motion** — Await significant device motion.  
Group: Sensor · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/significant_device_motion.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |

#### Template

```yaml
- id: significant_device_motion
  block: SignificantDeviceMotion
  onComplete: <next block id>  # OK — next block after this action
```

### UserAsleep

**User asleep?** — Await user falling asleep or waking up.  
Group: Sensor · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/user_asleep.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `minConfidence` | Minimum confidence | text, number or '=expr' |
| `maxConfidence` | Maximum confidence | text, number or '=expr' |
| `varConfidence` | Confidence (%) | variable name (bare word) — output (output) |
| `varAmbientLight` | Ambient light (%) | variable name (bare word) — output (output) |
| `varDeviceMotion` | Device motion (%) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: user_asleep
  block: UserAsleep
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  minConfidence:  # Minimum confidence — text, number or '=expr'
  maxConfidence:  # Maximum confidence — text, number or '=expr'
  varConfidence:  # Confidence (%) — variable name (bare word) — output
  varAmbientLight:  # Ambient light (%) — variable name (bare word) — output
  varDeviceMotion:  # Device motion (%) — variable name (bare word) — output
```

## Battery & power

### BatteryCharging

**Battery charging?** — Check if battery is charging.  
Group: Battery & power · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/battery_charging.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `varUntilFullyCharged` | Time until fully charged (seconds) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: battery_charging
  block: BatteryCharging
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  varUntilFullyCharged:  # Time until fully charged (seconds) — variable name (bare word) — output
```

### BatteryLevel

**Battery level?** — Check battery charge level.  
Group: Battery & power · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/battery_level.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum level | text, number or '=expr' |
| `maxLevel` | Maximum level | text, number or '=expr' |
| `varLevel` | Current level | variable name (bare word) — output (output) |

#### Template

```yaml
- id: battery_level
  block: BatteryLevel
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum level — text, number or '=expr'
  maxLevel:  # Maximum level — text, number or '=expr'
  varLevel:  # Current level — variable name (bare word) — output
```

### BatteryProperties

**Battery properties** — Get battery properties.  
Group: Battery & power · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/battery_properties.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `varCapacity` | Battery capacity (mAh) | variable name (bare word) — output (output) |
| `varRemainingPercent` | Remaining battery percent (%) | variable name (bare word) — output (output) |
| `varRemainingCharge` | Remaining battery charge (mAh) | variable name (bare word) — output (output) |
| `varRemainingEnergy` | Remaining battery energy (mWh) | variable name (bare word) — output (output) |
| `varUsageCurrentNow` | Battery usage current (mA) | variable name (bare word) — output (output) |
| `varUsageCurrentAverage` | Average battery usage current (mA) | variable name (bare word) — output (output) |
| `varVoltage` | Battery voltage (V) | variable name (bare word) — output (output) |
| `varTemperature` | Battery temperature (°C) | variable name (bare word) — output (output) |
| `varTechnology` | Battery technology | variable name (bare word) — output (output) |

#### Template

```yaml
- id: battery_properties
  block: BatteryProperties
  onComplete: <next block id>  # OK — next block after this action
  varCapacity:  # Battery capacity (mAh) — variable name (bare word) — output
  varRemainingPercent:  # Remaining battery percent (%) — variable name (bare word) — output
  varRemainingCharge:  # Remaining battery charge (mAh) — variable name (bare word) — output
  varRemainingEnergy:  # Remaining battery energy (mWh) — variable name (bare word) — output
  varUsageCurrentNow:  # Battery usage current (mA) — variable name (bare word) — output
  varUsageCurrentAverage:  # Average battery usage current (mA) — variable name (bare word) — output
  varVoltage:  # Battery voltage (V) — variable name (bare word) — output
  varTemperature:  # Battery temperature (°C) — variable name (bare word) — output
  varTechnology:  # Battery technology — variable name (bare word) — output
```

### CpuSpeedGet

**CPU speed get** — Get processor governor and speed.  
Group: Battery & power · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/cpu_speed_get.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `cpu` | Processor | one of the choices (value or title) or '=expr' |
| `varCpuCount` | Number of available CPUs | variable name (bare word) — output (output) |
| `varAvailableGovernors` | Array of available governors | variable name (bare word) — output (output) |
| `varGovernor` | Current governor | variable name (bare word) — output (output) |
| `varMinSpeed` | Current minimum speed (%) | variable name (bare word) — output (output) |
| `varMaxSpeed` | Current maximum speed (%) | variable name (bare word) — output (output) |
| `varUserSpeed` | Current userspace speed (%) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: cpu_speed_get
  block: CpuSpeedGet
  onComplete: <next block id>  # OK — next block after this action
  cpu:  # Processor — one of the choices (value or title) or '=expr'
  varCpuCount:  # Number of available CPUs — variable name (bare word) — output
  varAvailableGovernors:  # Array of available governors — variable name (bare word) — output
  varGovernor:  # Current governor — variable name (bare word) — output
  varMinSpeed:  # Current minimum speed (%) — variable name (bare word) — output
  varMaxSpeed:  # Current maximum speed (%) — variable name (bare word) — output
  varUserSpeed:  # Current userspace speed (%) — variable name (bare word) — output
```

### CpuSpeedSet

**CPU speed set** — Set processor governor and speed.  
Group: Battery & power · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/cpu_speed_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `cpu` | Processor | one of the choices (value or title) or '=expr' |
| `governor` | Governor | one of the choices (value or title) or '=expr' |
| `minSpeed` | Minimum speed | text, number or '=expr' |
| `maxSpeed` | Maximum speed | text, number or '=expr' |
| `userSpeed` | Userspace speed | text, number or '=expr' |

#### Template

```yaml
- id: cpu_speed_set
  block: CpuSpeedSet
  onComplete: <next block id>  # OK — next block after this action
  cpu:  # Processor — one of the choices (value or title) or '=expr'
  governor:  # Governor — one of the choices (value or title) or '=expr'
  minSpeed:  # Minimum speed — text, number or '=expr'
  maxSpeed:  # Maximum speed — text, number or '=expr'
  userSpeed:  # Userspace speed — text, number or '=expr'
```

### DeviceIdleModeActive

**Device doze mode active?** — Check if device is in idle “doze” mode.  
Group: Battery & power · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/device_idle_mode_active.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |

#### Template

```yaml
- id: device_idle_mode_active
  block: DeviceIdleModeActive
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
```

### DeviceIdleModeSetState

**Device doze mode set state** — Active or deactivate device idle “doze” mode.  
Group: Battery & power · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/device_idle_mode_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Device doze mode | one of: `0` Deactivate, `1` Activate, `2` Force activate |

#### Template

```yaml
- id: device_idle_mode_set_state
  block: DeviceIdleModeSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # Device doze mode — 0=Deactivate, 1=Activate, 2=Force activate
```

### DeviceInteractive

**Device interactive?** — Check if device is in an “interactive” state.  
Group: Battery & power · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/device_interactive.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |

#### Template

```yaml
- id: device_interactive
  block: DeviceInteractive
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
```

### DeviceKeepAwake

**Device keep awake** — Keep the CPU (optionally illuminating screen and keyboard) and/or Wi-Fi hardware awake.  
Group: Battery & power · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/device_keep_awake.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `wakeState` | Processor | one of: `0` Allow sleep, `1` CPU, `6` CPU and dim screen, `10` CPU and screen, `26` CPU, screen and keyboard |
| `wifiState` | Wi-Fi hardware | one of: `0` Allow sleep, `1` Full, `2` Scan only, `3` High performance |
| `wakeup` | Illumination | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: device_keep_awake
  block: DeviceKeepAwake
  onComplete: <next block id>  # OK — next block after this action
  wakeState:  # Processor — 0=Allow sleep, 1=CPU, 6=CPU and dim screen, 10=CPU and screen, 26=CPU, screen and keyboard
  wifiState:  # Wi-Fi hardware — 0=Allow sleep, 1=Full, 2=Scan only, 3=High performance
  wakeup:  # Illumination — true/false (stored as 1/0) or '=expr'
```

### DeviceReboot

**Device reboot** — Reboot the device.  
Group: Battery & power · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/device_reboot.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `reason` | Mode | one of: `@null` Normal, `bootloader` Bootloader, `recovery` Recovery |

#### Template

```yaml
- id: device_reboot
  block: DeviceReboot
  onComplete: <next block id>  # OK — next block after this action
  reason:  # Mode — @null=Normal, bootloader=Bootloader, recovery=Recovery
```

### DeviceRestart

**Device restart** — Soft reboot the device.  
Group: Battery & power · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/device_restart.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |

#### Template

```yaml
- id: device_restart
  block: DeviceRestart
  onComplete: <next block id>  # OK — next block after this action
```

### DeviceShutdown

**Device shutdown** — Shutdown (power off) the device.  
Group: Battery & power · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/device_shutdown.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |

#### Template

```yaml
- id: device_shutdown
  block: DeviceShutdown
  onComplete: <next block id>  # OK — next block after this action
```

### DisplayPowerMode

**Display power mode?** — Check power mode for a display.  
Group: Battery & power · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/display_power_mode.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `displayId` | Display id | text, number or '=expr' |
| `modes` | Power modes | one of: `0x2` Off, `0x4` On, `0x8` Doze (Android 5+), `0x10` Doze suspended (Android 5+), `0x40` On suspended (Android 9+) |
| `varCurrentMode` | Current power mode | variable name (bare word) — output (output) |

#### Template

```yaml
- id: display_power_mode
  block: DisplayPowerMode
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  displayId:  # Display id — text, number or '=expr'
  modes:  # Power modes — 0x2=Off, 0x4=On, 0x8=Doze (Android 5+), 0x10=Doze suspended (Android 5+), 0x40=On suspended (Android 9+)
  varCurrentMode:  # Current power mode — variable name (bare word) — output
```

### DisplayPowerModeSet

**Display power mode set** — Set power mode for a display, e.g. turn it off.  
Group: Battery & power · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/display_power_mode_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `displayId` | Display id | text, number or '=expr' |
| `mode` | Power mode | one of: `0x2` Off, `0x4` On, `0x8` Doze (Android 5+), `0x10` Doze suspended (Android 5+), `0x40` On suspended (Android 9+) |

#### Template

```yaml
- id: display_power_mode_set
  block: DisplayPowerModeSet
  onComplete: <next block id>  # OK — next block after this action
  displayId:  # Display id — text, number or '=expr'
  mode:  # Power mode — 0x2=Off, 0x4=On, 0x8=Doze (Android 5+), 0x10=Doze suspended (Android 5+), 0x40=On suspended (Android 9+)
```

### PowerSaveModeEnabled

**Power save mode enabled?** — Check if power save mode is enabled.  
Group: Battery & power · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/power_save_mode_enabled.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |

#### Template

```yaml
- id: power_save_mode_enabled
  block: PowerSaveModeEnabled
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
```

### PowerSaveModeSetState

**Power save mode set state** — Enable or disable power save mode.  
Group: Battery & power · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/power_save_mode_set_state.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Power save mode (Android 5+) | one of: `1` On, `0` Off |

#### Template

```yaml
- id: power_save_mode_set_state
  block: PowerSaveModeSetState
  onComplete: <next block id>  # OK — next block after this action
  state:  # Power save mode (Android 5+) — 1=On, 0=Off
```

### PowerSourcePlugged

**Power source plugged?** — Check if power source plugged in.  
Group: Battery & power · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/power_source_plugged.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `sources` | Power source | one of: `0x1` AC charger, `0x2` USB port, `0x4` Wireless (Android 4.2+) |
| `varCurrentSource` | Current power source | variable name (bare word) — output (output) |

#### Template

```yaml
- id: power_source_plugged
  block: PowerSourcePlugged
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  sources:  # Power source — 0x1=AC charger, 0x2=USB port, 0x4=Wireless (Android 4.2+)
  varCurrentSource:  # Current power source — variable name (bare word) — output
```

## Settings

### CyanogenModProfile

**CyanogenMod profile?** — Check active CyanogenMode profile.  
Group: Settings · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/cm_profile.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `uuid` | Profile UUID | one of the choices (value or title) or '=expr' |
| `varActiveUuid` | Active profile UUID | variable name (bare word) — output (output) |
| `varActiveName` | Active profile name | variable name (bare word) — output (output) |

#### Template

```yaml
- id: cyanogen_mod_profile
  block: CyanogenModProfile
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  uuid:  # Profile UUID — one of the choices (value or title) or '=expr'
  varActiveUuid:  # Active profile UUID — variable name (bare word) — output
  varActiveName:  # Active profile name — variable name (bare word) — output
```

### CyanogenModProfileSet

**CyanogenMod profile set** — Set active CyanogenMode profile.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/cm_profile_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `uuid` | Profile UUID | one of the choices (value or title) or '=expr' |

#### Template

```yaml
- id: cyanogen_mod_profile_set
  block: CyanogenModProfileSet
  onComplete: <next block id>  # OK — next block after this action
  uuid:  # Profile UUID — one of the choices (value or title) or '=expr'
```

### InputMethodPick

**Input method pick?** — Let user pick an input method (soft keyboard).  
Group: Settings · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/input_method_pick.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `timeout` | Timeout | number of seconds or '=expr' |
| `startActivity` | Show window | true/false (stored as 1/0) or '=expr' |
| `notificationChannelId` | Notification channel | text, number or '=expr' |
| `enabledOnly` | Enabled | true/false (stored as 1/0) or '=expr' |
| `showSubtypes` | Subtypes | true/false (stored as 1/0) or '=expr' |
| `varInputMethod` | Input method | variable name (bare word) — output (output) |
| `varInputMethodSubtype` | Input method subtype | variable name (bare word) — output (output) |

#### Template

```yaml
- id: input_method_pick
  block: InputMethodPick
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  timeout:  # Timeout — number of seconds or '=expr'
  startActivity:  # Show window — true/false (stored as 1/0) or '=expr'
  notificationChannelId:  # Notification channel — text, number or '=expr'
  enabledOnly:  # Enabled — true/false (stored as 1/0) or '=expr'
  showSubtypes:  # Subtypes — true/false (stored as 1/0) or '=expr'
  varInputMethod:  # Input method — variable name (bare word) — output
  varInputMethodSubtype:  # Input method subtype — variable name (bare word) — output
```

### InputMethodSet

**Input method set** — Set input method (soft keyboard).  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/input_method_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `inputMethod` | Input method | text, number or '=expr' |
| `inputMethodSubtype` | Input method subtype | text, number or '=expr' |
| `enable` | Enable | true/false (stored as 1/0) or '=expr' |

#### Template

```yaml
- id: input_method_set
  block: InputMethodSet
  onComplete: <next block id>  # OK — next block after this action
  inputMethod:  # Input method — text, number or '=expr'
  inputMethodSubtype:  # Input method subtype — text, number or '=expr'
  enable:  # Enable — true/false (stored as 1/0) or '=expr'
```

### InterruptionFilter

**Interruptions?** — Check interruptions (Do Not Disturb) setting.  
Group: Settings · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/interruption_filter.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `filter` | Interruptions | one of: `0x1` Always interrupt, `0x2` Only allow “priority” interruptions, `0x4` Don’t interrupt (total silence), `0x8` Only allow alarms (Android 6+) |
| `varCurrentFilter` | Current interruptions | variable name (bare word) — output (output) |

#### Template

```yaml
- id: interruption_filter
  block: InterruptionFilter
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  filter:  # Interruptions — 0x1=Always interrupt, 0x2=Only allow “priority” interruptions, 0x4=Don’t interrupt (total silence), 0x8=Only allow alarms (Android 6+)
  varCurrentFilter:  # Current interruptions — variable name (bare word) — output
```

### InterruptionFilterSet

**Interruptions set** — Set interruptions (Do Not Disturb) setting.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/interruption_filter_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Interruptions | one of: `0x1` Always interrupt, `0x2` Only allow “priority” interruptions, `0x4` Don’t interrupt (total silence), `0x8` Only allow alarms (Android 6+) |

#### Template

```yaml
- id: interruption_filter_set
  block: InterruptionFilterSet
  onComplete: <next block id>  # OK — next block after this action
  state:  # Interruptions — 0x1=Always interrupt, 0x2=Only allow “priority” interruptions, 0x4=Don’t interrupt (total silence), 0x8=Only allow alarms (Android 6+)
```

### NotificationPolicyGet

**Notification policy get** — Get (Do Not Disturb) policy for “priority” notifications.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/notification_policy_get.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `varCurrentReminders` | Current reminders policy | variable name (bare word) — output (output) |
| `varCurrentEvents` | Current events policy | variable name (bare word) — output (output) |
| `varCurrentMessages` | Current messages policy | variable name (bare word) — output (output) |
| `varCurrentCalls` | Current calls policy | variable name (bare word) — output (output) |
| `varCurrentRepeatCallers` | Current repeat callers policy | variable name (bare word) — output (output) |
| `varCurrentAlarms` | Current alarms policy (Android 9+) | variable name (bare word) — output (output) |
| `varCurrentMedia` | Current media policy (Android 9+) | variable name (bare word) — output (output) |
| `varCurrentSystem` | Current system policy (Android 9+) | variable name (bare word) — output (output) |
| `varCurrentConversations` | Current conversations policy (Android 11+) | variable name (bare word) — output (output) |
| `varCurrentSuppressedEffects` | Currently blocked disturbances (Android 7+) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: notification_policy_get
  block: NotificationPolicyGet
  onComplete: <next block id>  # OK — next block after this action
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  varCurrentReminders:  # Current reminders policy — variable name (bare word) — output
  varCurrentEvents:  # Current events policy — variable name (bare word) — output
  varCurrentMessages:  # Current messages policy — variable name (bare word) — output
  varCurrentCalls:  # Current calls policy — variable name (bare word) — output
  varCurrentRepeatCallers:  # Current repeat callers policy — variable name (bare word) — output
  varCurrentAlarms:  # Current alarms policy (Android 9+) — variable name (bare word) — output
  varCurrentMedia:  # Current media policy (Android 9+) — variable name (bare word) — output
  varCurrentSystem:  # Current system policy (Android 9+) — variable name (bare word) — output
  varCurrentConversations:  # Current conversations policy (Android 11+) — variable name (bare word) — output
  varCurrentSuppressedEffects:  # Currently blocked disturbances (Android 7+) — variable name (bare word) — output
```

### NotificationPolicySet

**Notification policy set** — Set (Do Not Disturb) policy for “priority” notifications.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/notification_policy_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `reminders` | Reminders | one of: `0x0` None, `0x1` All |
| `events` | Events | one of: `0x0` None, `0x1` All |
| `messages` | Messages | one of: `0x0` None, `0x1` From anyone, `0x2` From contacts only, `0x4` From starred contacts only |
| `calls` | Calls | one of: `0x0` None, `0x1` From anyone, `0x2` From contacts only, `0x4` From starred contacts only |
| `repeatCallers` | Repeat callers | one of: `0x0` None, `0x1` All |
| `alarms` | Alarms (Android 9+) | one of: `0x0` None, `0x1` All |
| `media` | Media (Android 9+) | one of: `0x0` None, `0x1` All |
| `system` | System (Android 9+) | one of: `0x0` None, `0x1` All |
| `conversations` | Conversations (Android 11+) | one of: `0x0` None, `0x1` All, `0x2` Important only |
| `suppressedEffects` | Block disturbances (Android 7+) | one of: `0x0` None, `0x3` All, `0x1` When screen is off, `0x2` When screen is on |

#### Template

```yaml
- id: notification_policy_set
  block: NotificationPolicySet
  onComplete: <next block id>  # OK — next block after this action
  reminders:  # Reminders — 0x0=None, 0x1=All
  events:  # Events — 0x0=None, 0x1=All
  messages:  # Messages — 0x0=None, 0x1=From anyone, 0x2=From contacts only, 0x4=From starred contacts only
  calls:  # Calls — 0x0=None, 0x1=From anyone, 0x2=From contacts only, 0x4=From starred contacts only
  repeatCallers:  # Repeat callers — 0x0=None, 0x1=All
  alarms:  # Alarms (Android 9+) — 0x0=None, 0x1=All
  media:  # Media (Android 9+) — 0x0=None, 0x1=All
  system:  # System (Android 9+) — 0x0=None, 0x1=All
  conversations:  # Conversations (Android 11+) — 0x0=None, 0x1=All, 0x2=Important only
  suppressedEffects:  # Block disturbances (Android 7+) — 0x0=None, 0x3=All, 0x1=When screen is off, 0x2=When screen is on
```

### RingerMode

**Ringer mode?** — Check ringer mode used.  
Group: Settings · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/ringer_mode.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `mode` | Ringer mode | one of: `2` Normal, `0` Silent, `1` Vibrate |
| `varCurrentMode` | Current ringer mode | variable name (bare word) — output (output) |

#### Template

```yaml
- id: ringer_mode
  block: RingerMode
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  mode:  # Ringer mode — 2=Normal, 0=Silent, 1=Vibrate
  varCurrentMode:  # Current ringer mode — variable name (bare word) — output
```

### RingerModeSet

**Ringer mode set** — Set ringer mode.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/ringer_mode_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `state` | Ringer mode | one of: `2` Normal, `0` Silent, `1` Vibrate |

#### Template

```yaml
- id: ringer_mode_set
  block: RingerModeSet
  onComplete: <next block id>  # OK — next block after this action
  state:  # Ringer mode — 2=Normal, 0=Silent, 1=Vibrate
```

### RingtoneGet

**Ringtone get** — Get default ringtone sound.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/ringtone_get.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `ringtoneType` | Ringtone type | one of: `4` Alarm, `2` Notification, `1` Ringtone |
| `varSoundUri` | Sound URI | variable name (bare word) — output (output) |

#### Template

```yaml
- id: ringtone_get
  block: RingtoneGet
  onComplete: <next block id>  # OK — next block after this action
  ringtoneType:  # Ringtone type — 4=Alarm, 2=Notification, 1=Ringtone
  varSoundUri:  # Sound URI — variable name (bare word) — output
```

### RingtoneSet

**Ringtone set** — Set default ringtone sound.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/ringtone_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `ringtoneType` | Ringtone type | one of: `4` Alarm, `2` Notification, `1` Ringtone |
| `soundUri` | Sound URI | text, number or '=expr' |

#### Template

```yaml
- id: ringtone_set
  block: RingtoneSet
  onComplete: <next block id>  # OK — next block after this action
  ringtoneType:  # Ringtone type — 4=Alarm, 2=Notification, 1=Ringtone
  soundUri:  # Sound URI — text, number or '=expr'
```

### ScreenBrightness

**Screen brightness?** — Check screen brightness level or automatically adjusted.  
Group: Settings · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/screen_brightness.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum brightness | text, number or '=expr' |
| `maxLevel` | Maximum brightness | text, number or '=expr' |
| `varLevel` | Current brightness | variable name (bare word) — output (output) |
| `scale` | Scale | one of: `0` Linear, `1` Logarithmic |
| `auto` | Automatic | one of: `1` On, `0` Off |
| `varAuto` | Current automatic | variable name (bare word) — output (output) |
| `varAdjustment` | Current adjustment (Android 4+) | variable name (bare word) — output (output) |

#### Template

```yaml
- id: screen_brightness
  block: ScreenBrightness
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum brightness — text, number or '=expr'
  maxLevel:  # Maximum brightness — text, number or '=expr'
  varLevel:  # Current brightness — variable name (bare word) — output
  scale:  # Scale — 0=Linear, 1=Logarithmic
  auto:  # Automatic — 1=On, 0=Off
  varAuto:  # Current automatic — variable name (bare word) — output
  varAdjustment:  # Current adjustment (Android 4+) — variable name (bare word) — output
```

### ScreenBrightnessSet

**Screen brightness set** — Set screen brightness level or automatic adjustment.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/screen_brightness_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `level` | Brightness | text, number or '=expr' |
| `scale` | Scale | one of: `0` Linear, `1` Logarithmic |
| `auto` | Automatic | true/false (stored as 1/0) or '=expr' |
| `adjustment` | Adjustment (Android 4.1+) | text, number or '=expr' |

#### Template

```yaml
- id: screen_brightness_set
  block: ScreenBrightnessSet
  onComplete: <next block id>  # OK — next block after this action
  level:  # Brightness — text, number or '=expr'
  scale:  # Scale — 0=Linear, 1=Logarithmic
  auto:  # Automatic — true/false (stored as 1/0) or '=expr'
  adjustment:  # Adjustment (Android 4.1+) — text, number or '=expr'
```

### ScreenOffTimeout

**Screen off timeout?** — Check screen off timeout.  
Group: Settings · decision block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/screen_off_timeout.html)

#### Fields

| field | label | value |
|---|---|---|
| `onPositive` | YES — next block when the decision is true / the event happened | arrow: id/label of the next block |
| `onNegative` | NO — next block when the decision is false / timed out | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `minLevel` | Minimum timeout | number of seconds or '=expr' |
| `maxLevel` | Maximum timeout | number of seconds or '=expr' |
| `varLevel` | Current timeout | variable name (bare word) — output (output) |

#### Template

```yaml
- id: screen_off_timeout
  block: ScreenOffTimeout
  onPositive: <next block id>  # YES — next block when the decision is true / the event happened
  onNegative: <next block id>  # NO — next block when the decision is false / timed out
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  minLevel:  # Minimum timeout — number of seconds or '=expr'
  maxLevel:  # Maximum timeout — number of seconds or '=expr'
  varLevel:  # Current timeout — variable name (bare word) — output
```

### ScreenOffTimeoutSet

**Screen off timeout set** — Set the screen off timeout.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/screen_off_timeout_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `level` | Timeout | number of seconds or '=expr' |

#### Template

```yaml
- id: screen_off_timeout_set
  block: ScreenOffTimeoutSet
  onComplete: <next block id>  # OK — next block after this action
  level:  # Timeout — number of seconds or '=expr'
```

### SystemLanguageGet

**System language get** — Get the current system language.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/system_language_get.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `varLanguage` | Language | variable name (bare word) — output (output) |

#### Template

```yaml
- id: system_language_get
  block: SystemLanguageGet
  onComplete: <next block id>  # OK — next block after this action
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  varLanguage:  # Language — variable name (bare word) — output
```

### SystemLanguageSet

**System language set** — Set the current system language.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/system_language_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `language` | Language | text, number or '=expr' |

#### Template

```yaml
- id: system_language_set
  block: SystemLanguageSet
  onComplete: <next block id>  # OK — next block after this action
  language:  # Language — text, number or '=expr'
```

### SystemPropertyGet

**System property get** — Get the current value of a system property.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/system_property_get.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `name` | Name | text, number or '=expr' |
| `varValue` | Current property value | variable name (bare word) — output (output) |

#### Template

```yaml
- id: system_property_get
  block: SystemPropertyGet
  onComplete: <next block id>  # OK — next block after this action
  name:  # Name — text, number or '=expr'
  varValue:  # Current property value — variable name (bare word) — output
```

### SystemSettingGet

**System setting get** — Get the current value of a system setting.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/system_setting_get.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `0` |
| `category` | Category | one of: `2` Global (Android 4.2+), `1` Secure, `0` System |
| `name` | Name | one of: `accessibility_display_inversion_enabled` Accessibility display inversion enabled (Android 5+), `accessibility_enabled` Accessibility enabled, `accelerometer_rotation` Accelerometer rotation, `adb_enabled` ADB enabled, `airplane_mode_on` Airplane mode on, `airplane_mode_radios` Airplane mode radios, `alarm_alert` Alarm alert, `allowed_geolocation_origins` Allowed geolocation origins, `allow_mock_location` Allow mock location, `always_finish_activities` Always finish activities, `android_id` Android id, `animator_duration_scale` Animator duration scale (Android 4.1+), `auto_caps` Text auto caps, `auto_punctuate` Text auto punctuate, `auto_replace` Text auto replace, `auto_time` Auto time, `auto_time_zone` Auto time zone, `background_data` Background data, `bluetooth_discoverability` Bluetooth discoverability, `bluetooth_discoverability_timeout` Bluetooth discoverability timeout, `bluetooth_on` Bluetooth on, `data_roaming` Data roaming, `date_format` Date format, `debug_app` Debug app, `default_input_method` Default input method, `development_settings_enabled` Development settings enabled (Android 4.1+), `device_provisioned` Device provisioned, `dim_screen` Dim screen, `dtmf_tone` DTMF tone, `dtmf_tone_type` DTMF tone type, `enabled_accessibility_services` Enabled accessibility services, `enabled_input_methods` Enabled input methods, `end_button_behavior` End button behavior, `font_scale` Font scale, `haptic_feedback_enabled` Haptic feedback enabled, `http_proxy` HTTP proxy, `install_non_market_apps` Install non-market apps, `input_method_selector_visibility` Input method selector visibility, `location_mode` Location mode (Android 4.3+), `location_providers_allowed` Location providers allowed, `lock_pattern_autolock` Lock pattern autolock, `lock_pattern_tactile_feedback_enabled` Lock pattern tactile feedback enabled, `lock_pattern_visible_pattern` Lock pattern visible, `mode_ringer_streams_affected` Mode ringer streams affected, `mute_streams_affected` Mute streams affected, `network_preference` Network preference, `next_alarm_formatted` Next alarm formatted, `notification_sound` Notification sound, `ringtone` Ringtone, `screen_brightness` Screen brightness, `screen_brightness_mode` Screen brightness mode, `screen_off_timeout` Screen off timeout, `selected_input_method_subtype` Selected input method subtype, `settings_classname` Settings class name, `setup_wizard_has_run` Setup wizard has run, `show_processes` Show processes, `speak_password` Accessibility speak password (Android 4.0.3+), `sound_effects_enabled` Sound effects enabled, `stay_on_while_plugged_in` Stay on while plugged in, `show_password` Show password, `time_12_24` Time 12/24, `transition_animation_scale` Transition animation scale, `touch_exploration_enabled` Touch exploration enabled, `tts_default_pitch` TTS default pitch, `tts_default_rate` TTS default rate, `tts_default_synth` TTS default synth, `tts_enabled_plugins` TTS enabled plugins, `usb_mass_storage_enabled` USB mass storage enabled, `user_rotation` User rotation, `use_google_mail` Use Google mail, `vibrate_when_ringing` Vibrate when ringing, `wait_for_debugger` Wait for debugger, `wallpaper_activity` Wallpaper activity, `wifi_max_dhcp_retry_count` Wi-Fi max DHCP retry count, `wifi_mobile_data_transition_wakelock_timeout_ms` Wi-Fi mobile data transition wakelock timeout, `wifi_networks_available_notification_on` Wi-Fi networks available notification on, `wifi_networks_available_repeat_delay` Wi-Fi networks available repeat delay, `wifi_num_open_networks_kept` Wi-Fi number of open networks kept, `wifi_on` Wi-Fi on, `wifi_sleep_policy` Wi-Fi sleep policy, `wifi_static_dns1` Wi-Fi static DNS 1, `wifi_static_dns2` Wi-Fi static DNS 2, `wifi_static_gateway` Wi-Fi static gateway, `wifi_static_ip` Wi-Fi static IP, `wifi_static_netmask` Wi-Fi static network, `wifi_use_static_ip` Wi-Fi use static IP, `wifi_watchdog_on` Wi-Fi watchdog on, `window_animation_scale` Window animation scale |
| `varValue` | Current setting value | variable name (bare word) — output (output) |

#### Template

```yaml
- id: system_setting_get
  block: SystemSettingGet
  onComplete: <next block id>  # OK — next block after this action
  continuity: 0  # Proceed — 0=Immediately, 1=When changed
  category:  # Category — 2=Global (Android 4.2+), 1=Secure, 0=System
  name:  # Name — accessibility_display_inversion_enabled=Accessibility display inversion enabled (Android 5+), accessibility_enabled=Accessibility enabled, accelerometer_rotation=Accelerometer rotation, adb_enabled=ADB enabled, airplane_mode_on=Airplane mode on, airplane_mode_radios=Airplane mode radios, …
  varValue:  # Current setting value — variable name (bare word) — output
```

### SystemSettingSet

**System setting set** — Change the value of a system setting.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/system_setting_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `category` | Category | one of: `2` Global (Android 4.2+), `1` Secure, `0` System; app default `0` |
| `name` | Name | one of: `accessibility_display_inversion_enabled` Accessibility display inversion enabled (Android 5+), `accessibility_enabled` Accessibility enabled, `accelerometer_rotation` Accelerometer rotation, `adb_enabled` ADB enabled, `airplane_mode_on` Airplane mode on, `airplane_mode_radios` Airplane mode radios, `alarm_alert` Alarm alert, `allowed_geolocation_origins` Allowed geolocation origins, `allow_mock_location` Allow mock location, `always_finish_activities` Always finish activities, `android_id` Android id, `animator_duration_scale` Animator duration scale (Android 4.1+), `auto_caps` Text auto caps, `auto_punctuate` Text auto punctuate, `auto_replace` Text auto replace, `auto_time` Auto time, `auto_time_zone` Auto time zone, `background_data` Background data, `bluetooth_discoverability` Bluetooth discoverability, `bluetooth_discoverability_timeout` Bluetooth discoverability timeout, `bluetooth_on` Bluetooth on, `data_roaming` Data roaming, `date_format` Date format, `debug_app` Debug app, `default_input_method` Default input method, `development_settings_enabled` Development settings enabled (Android 4.1+), `device_provisioned` Device provisioned, `dim_screen` Dim screen, `dtmf_tone` DTMF tone, `dtmf_tone_type` DTMF tone type, `enabled_accessibility_services` Enabled accessibility services, `enabled_input_methods` Enabled input methods, `end_button_behavior` End button behavior, `font_scale` Font scale, `haptic_feedback_enabled` Haptic feedback enabled, `http_proxy` HTTP proxy, `install_non_market_apps` Install non-market apps, `input_method_selector_visibility` Input method selector visibility, `location_mode` Location mode (Android 4.3+), `location_providers_allowed` Location providers allowed, `lock_pattern_autolock` Lock pattern autolock, `lock_pattern_tactile_feedback_enabled` Lock pattern tactile feedback enabled, `lock_pattern_visible_pattern` Lock pattern visible, `mode_ringer_streams_affected` Mode ringer streams affected, `mute_streams_affected` Mute streams affected, `network_preference` Network preference, `next_alarm_formatted` Next alarm formatted, `notification_sound` Notification sound, `ringtone` Ringtone, `screen_brightness` Screen brightness, `screen_brightness_mode` Screen brightness mode, `screen_off_timeout` Screen off timeout, `selected_input_method_subtype` Selected input method subtype, `settings_classname` Settings class name, `setup_wizard_has_run` Setup wizard has run, `show_processes` Show processes, `speak_password` Accessibility speak password (Android 4.0.3+), `sound_effects_enabled` Sound effects enabled, `stay_on_while_plugged_in` Stay on while plugged in, `show_password` Show password, `time_12_24` Time 12/24, `transition_animation_scale` Transition animation scale, `touch_exploration_enabled` Touch exploration enabled, `tts_default_pitch` TTS default pitch, `tts_default_rate` TTS default rate, `tts_default_synth` TTS default synth, `tts_enabled_plugins` TTS enabled plugins, `usb_mass_storage_enabled` USB mass storage enabled, `user_rotation` User rotation, `use_google_mail` Use Google mail, `vibrate_when_ringing` Vibrate when ringing, `wait_for_debugger` Wait for debugger, `wallpaper_activity` Wallpaper activity, `wifi_max_dhcp_retry_count` Wi-Fi max DHCP retry count, `wifi_mobile_data_transition_wakelock_timeout_ms` Wi-Fi mobile data transition wakelock timeout, `wifi_networks_available_notification_on` Wi-Fi networks available notification on, `wifi_networks_available_repeat_delay` Wi-Fi networks available repeat delay, `wifi_num_open_networks_kept` Wi-Fi number of open networks kept, `wifi_on` Wi-Fi on, `wifi_sleep_policy` Wi-Fi sleep policy, `wifi_static_dns1` Wi-Fi static DNS 1, `wifi_static_dns2` Wi-Fi static DNS 2, `wifi_static_gateway` Wi-Fi static gateway, `wifi_static_ip` Wi-Fi static IP, `wifi_static_netmask` Wi-Fi static network, `wifi_use_static_ip` Wi-Fi use static IP, `wifi_watchdog_on` Wi-Fi watchdog on, `window_animation_scale` Window animation scale |
| `value` | Value | text, number or '=expr' |

#### Template

```yaml
- id: system_setting_set
  block: SystemSettingSet
  onComplete: <next block id>  # OK — next block after this action
  category: 0  # Category — 2=Global (Android 4.2+), 1=Secure, 0=System
  name:  # Name — accessibility_display_inversion_enabled=Accessibility display inversion enabled (Android 5+), accessibility_enabled=Accessibility enabled, accelerometer_rotation=Accelerometer rotation, adb_enabled=ADB enabled, airplane_mode_on=Airplane mode on, airplane_mode_radios=Airplane mode radios, …
  value:  # Value — text, number or '=expr'
```

### WallpaperColorsGet

**Wallpaper colors get** — Get the wallpaper colors, as used for theming.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wallpaper_colors_get.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `continuity` | Proceed | one of: `0` Immediately, `1` When changed; app default `1` |
| `which` | Which | one of: `0x1` System, `0x2` Lock screen |
| `varColorModel` | Color model | variable name (bare word) — output (output) |
| `varPrimaryColorComponents` | Primary color components | variable name (bare word) — output (output) |
| `varSecondaryColorComponents` | Secondary color components | variable name (bare word) — output (output) |
| `varTertiaryColorComponents` | Tertiary color components | variable name (bare word) — output (output) |

#### Template

```yaml
- id: wallpaper_colors_get
  block: WallpaperColorsGet
  onComplete: <next block id>  # OK — next block after this action
  continuity: 1  # Proceed — 0=Immediately, 1=When changed
  which:  # Which — 0x1=System, 0x2=Lock screen
  varColorModel:  # Color model — variable name (bare word) — output
  varPrimaryColorComponents:  # Primary color components — variable name (bare word) — output
  varSecondaryColorComponents:  # Secondary color components — variable name (bare word) — output
  varTertiaryColorComponents:  # Tertiary color components — variable name (bare word) — output
```

### WallpaperImageSet

**Wallpaper image set** — Set home screen wallpaper to an image.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wallpaper_image_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `imageUri` | Image URI | text, number or '=expr' |
| `which` | Which | one of: `0x1` System, `0x2` Lock screen (Android 7+) |

#### Template

```yaml
- id: wallpaper_image_set
  block: WallpaperImageSet
  onComplete: <next block id>  # OK — next block after this action
  imageUri:  # Image URI — text, number or '=expr'
  which:  # Which — 0x1=System, 0x2=Lock screen (Android 7+)
```

### WallpaperLiveSet

**Wallpaper live set** — Set a live home screen wallpaper.  
Group: Settings · action block · [full description on llamalab.com](https://llamalab.com/automate/doc/block/wallpaper_live_set.html)

#### Fields

| field | label | value |
|---|---|---|
| `onComplete` | OK — next block after this action | arrow: id/label of the next block |
| `packageName` | Package | app package name text, e.g. com.android.chrome |
| `className` | Service class | text, number or '=expr' |
| `which` | Which | one of: `0x1` System, `0x2` Lock screen (Android 14+) |

#### Template

```yaml
- id: wallpaper_live_set
  block: WallpaperLiveSet
  onComplete: <next block id>  # OK — next block after this action
  packageName:  # Package — app package name text, e.g. com.android.chrome
  className:  # Service class — text, number or '=expr'
  which:  # Which — 0x1=System, 0x2=Lock screen (Android 14+)
```
