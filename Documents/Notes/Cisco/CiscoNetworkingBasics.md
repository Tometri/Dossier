---
tags:
  - cisco
  - networking
  - concept
---

# Networking

## Network Types

Internet-> Worldwide collection of interconnected networks using common standards to exchange information.

Local Networks:
Small Home Networks-> Connect a few computers to each other and to the internet.
Small Office and Home Office Networks(SOHO)-> Allows computers in a home office or a remote office to connect to a corporate network, or access centralized, shared resources.
Medium to Large-> Can have many locations with hundreds or thousands of interconnected hosts.
World Wide Networks-> The internet is a network of networks that connects hundreds of millions of computers world wide.

Mobile Devices:
Smartphone-> Able to connect to the internet from almost anywhere. Combine functions of many products such as telephone, camera, GPS, media player, etc.
Tablet-> Similar to smartphones with additional screen size.
Smartwatch-> Can connect to a smartphone and provide alerts or messages. Additional functions such as counting steps (pedometer) or heart rate monitoring.
Smart Glasse-> Wearable computer in the form of glasses that displays information in a tiny screen similar to a Heads-Up Display (HUD).

Connected Home Devices:
Security System-> Can be monitored and configured remotely.
Appliances-> Refrigerators, ovens, dishwashers, etc which can be connected to the internet.
Smart TV-> Television with internet access
Gaming Consoles-> Console that can download games or allow playing with others via the internet.

Other Connected Devices:
Smart Cars-> Cars which connect to the internet to access maps, audio/video content, travel information. Can also connect to smartphones/tablets.
Radio Frequency Identification (RFID) Tags-> Can be placed in or on objects to track or monitor sensors for many conditions.
Sensors and Actuators-> Sensors can provide environmental data (temp., humidity, wind speed, etc) which allows actuators to trigger based on conditions relayed from sensors.
Medical Devices-> Pacemakers, insulin pumps, hospital monitors give feedback based on vital signs.

## Data Transmission

Computers and networks only communicate with [[assembly|binary]] digits (bits). A bit can only be stored/transmitted in two possible states: 1 (on) or 0 (off). Binary codes, such as those defined in ASCII (American Standard Code for Information Interchange), use bits to represent and interpret things such as letters or numbers. In ASCII each character is represented with eight bits.
Bytes are groups of eight bits.

Common methods of data transmission are electrical, optical, and wireless signals.
Electrical-> Data represented as electrical pulses on copper wire.
Optical-> Data converted into electrical signals and transmitted as pulses of light.
Wireless-> Infrared, microwave, or radio waves transmit data through the air.

Types of Data:
Volunteered-> Created and explicitly shared.
Observed-> Captured by recording the actions of individuals, such as location while using a phone.
Inferred-> Data such as a credit score, which is based on an analysis of volunteered or observed data.

## Bandwidth

Bandwidth is the capacity of a medium to carry data. Digital bandwidth measures the amount of data that can flow from one place to another in a given amount of time, and is usually measured in the number of bits that (theoretically) can be sent across the media in a second.
Common measurements are bps, Kbps, Mbps, Gbps, and Tbps.
Bits-per-second(bps)-> 1 bps = fundamental unit of bandwidth.
Kilobits-per-second(Kbps)-> 1 Kbps = 1,000 bps = 10³bps
Megabits-per-second(Mbps)-> 1 Mbps = 1,000,000 bps =
Gigabits-per-second(Gbps)-> 1 Gbps = 1,000,000,000 bps =
Terabits-per-second(Tbps)-> 1 Tbps = 1,000,000,000,000 bps =

## Throughput

Throughput is the measure of the transfer of bits across the media over a given period of time. Due to multiple factors, throughput does not match the specified bandwidth. These include the amount of data sent/received over a connection, types of data being transmitted, and latency created by the number of network devices encountered between source and destinations.
Latency refers to the amount of time, including delays, for data to travel from one point to another.

## Client and Server Roles

All computers connected to a network that directly participate in network communication are classified as hosts. Hosts can send and receive messages on the network.
In modern networks, computer hosts can act as a client, a server, or both--this is determined by the software installed on the host.
Servers are hosts that have software installed which enable them to provide information, like email or web pages, to other hosts on the network.
Each service requires separate server software. Ex: a host requires a web server to provide web services to the network.
Clients are computer hosts that have software installed that enables the hosts to request and display information obtained from a server. Ex: a web browser installed on the client.
The web server runs web software. The client uses browser software to access web pages on the server.

## Peer-to-Peer Networks (P2P)

P2P networks work when many computers function as both servers and clients on the network.
The simplest version of this consists of two directly connected (wired or wirelessly), with both exchanging data as necessary with each other; acting as either a client or a server as necessary.
Multiple computers can also be connected using a network device, such as a switch, to create a larger P2P network.
The main disadvantage is that performance of a host can be slowed down if it is acting as both server and client at the same time.

Advantages:

- easy to set up
- less complex
- lower cost
- used for simple tasks such as transferring files

Disadvantages:

- No central administration
- Not as secure
- Not scalable
- All devices may act as both server and client, slowing performance

## Peer-to-Peer Applications

P2P applications allow devices to act as both client/server within the same communication. P2P apps require each end device to provide a user interface and to run a background service.

## Multiple Roles in the Network

A single computer can run multiple types of server software (file server, email server, web server, etc.), and a single computer can run multiple types of client software.
Every server software providing a service needs a client software to access the service.
With multiple clients installed a host can connect to multiple servers, allowing a user to check email in a web page while listening to radio and instant messaging.

## Network Infrastructure

Network infrastructure contains three categories of hardware components.
End Devices-> Desktop computer, laptop, printer, IP phone, wireless tablet, etc.
Intermediate Devices-> Wireless router, LAN switch, router, multilayer switch, firewall appliance.
Network Media-> Wireless media, LAN media, WAN media.

An end device (or host) is either the source or the destination od messages transmitted over a network. Addresses are used to identify hosts. When a host initiates communications it uses the address of the destination host to specify where the message should be sent.

## ISP Services

An Internet Service Provider (ISP) provides the link between a home network and the internet. ISPs also provide additional services, these include: web hosting, FTP hosting, App and Media hosting, technical support, Voice Over IP (VOIP), POP internet access, equipment co-location, etc.

## ISP Connections

"The interconnection of ISPs that forms the backbone of the internet is a complex web of fiber-optic cables with expensive networking switches and routers that direct the flow of information between source and destination hosts. Average home users are not aware of the infrastructure outside of their network. For a home user, connecting to the ISP is a fairly uncomplicated process."
The simplest ISP connection is: "It consists of a modem that provides a direct connection between a computer and the ISP. This option should not be used though, because your computer is not protected on the internet."
The most common type of connection uses a router: "It consists of using a wireless integrated router to connect to the ISP. The router includes a switch to connect wired hosts and a wireless AP to connect wireless hosts. The router also provides client IP addressing information and security for inside hosts."

## Cable and DSL Connections

Cable-> "Typically offered by cable television service providers, the internet data signal is carried on the same coaxial cable that delivers cable television. It provides a high bandwidth, always on, connection to the internet. A special cable modem separates the internet data signal from the other signals carried on the cable and provides an Ethernet connection to a host computer or LAN."
Digital-Subscriber-Line(DSL)-> "Provides a high bandwidth, always on, connection to the internet. It requires a special high-speed modem that separates the DSL signal from the telephone signal and provides an Ethernet connection to a host computer or LAN. DSL runs over a telephone line, with the line split into three channels. One channel is used for voice telephone calls. This channel allows an individual to receive phone calls without disconnecting from the internet. A second channel is a faster download channel, used to receive information from the internet. The third channel is used for sending or uploading information. This channel is usually slightly slower than the download channel. The quality and speed of the DSL connection depends mainly on the quality of the phone line and the distance from the central office of your phone company The farther you are from the central office, the slower the connection."
Cellular-> "Cellular internet access uses a cell phone network to connect. Wherever you can get a cellular signal, you can get cellular internet access. Performance will be limited by the capabilities of the phone and the cell tower to which it is connected. The availability of cellular internet access is a real benefit for people in areas that would otherwise have no internet connectivity at all, or for people who are constantly on the move. The downside of cellular connectivity is that the carrier usually meters the bandwidth usage of the connection and may charge extra for bandwidth that exceeds the contract data plan."
Satellite-> "Satellite service is a good option for homes or offices that do not have access to DSL or cable. Satellite dishes (see figure) require a clear line of sight to the satellite and so might be difficult in heavily wooded areas or places with other overhead obstructions. Speeds will vary depending on the contract, though they are generally good. Equipment and installation costs can be high (although check the provider for special deals), with a moderate monthly fee thereafter. Like cellular access, the availability of satellite internet access is a real benefit in areas that would otherwise have no internet connectivity at all."
Dial-up-> "An inexpensive option that uses any phone line and a modem. To connect to the ISP, a user calls the ISP access phone number. The low bandwidth provided by a dial-up modem connection is usually not sufficient for large data transfer, although it is useful for mobile access while traveling. A modem dial-up connection should only be considered when higher speed connection options are not available."

## Wireless and Mobile Networks

Global Positioning System(GPS)-> Uses satellite to transmit signals which can be received by a smartphone, or other GPS compatible devices, to calculate location to an accuracy of within ten meters.
Wi-Fi-> Transmitters and recivers located within a phone enable the connection to local networks and the internet. A hotspot is an area where Wi-Fi signals are available. Wi-Fi network connections on the phone are similar to the network connections on a laptop computer.
Bluetooth-> Low-power, short-range wireless technology intended to replace wired connectivity for accessories such as speakers, headphones, and microphones. It can transmit data and voice, and be used to create small local networks that allow multiple devices to connect and communicate over short distances.
Near Field Communnication(NFC)-> A wireless communication technology that enables data to be exchanged by devices that are in very close proximity to each other (Usually less than a few centimeters.)

## LAN Wireless Frequencies

The most frequently used wireless technologies in home networks are in the unlicensed 2.4 GHz and 5 GHz frequency ranges. Bluetooth makes use of the 2.4 GHz band: it is limited to low-speed, short-range communications, but has the advantage of communicating with many devices at the same time. Other technologies using the 2.4/5 GHz bands are the modern wireless LAN technologies that conform to the various IEEE 802.11 standards. 802.11 devices transmit at a much higher power level giving them a great range and improved throughput. Certain areas of the electro-magnetic spectrum can be used without a permit.

## Wired Network Technologies

The most commonly implemented wired protocol is the Ethernet protocol. Ehternet uses a suite of protocols that allow network devices to communicate over a wired LAN connection. An Ethernet LAN can connect devices using many types of wiring media. Directly connected devices use an Ethernet patch cable, usually unshielded twisted pair.

Category 5e cable-> The most common wiring in LAN, made up of four pairs of wires that are twisted to reduce electrical interference.
Coaxial cable-> Has an inner wire surrounded by a tubular insulating layer, that is then surrounded by a tubular conducting shield. Most coax cables have an external insulating sheath or jacket.
Fiber optic cable-> Can either be glass or plastic with a diameter about the same as a human hair and it can carry digital information at very high speeds over long distances. They have a very high bandwidth, enabling them to carry very large amounts of data.

## Wireless Standards

A number of standards have been developed to ensure wireless devices can communicate. They specify the radio frequency (RF) spectrum used, data rates, how the information is transmitted, etc. The main organization responsible for the creation of wireless technical standards is the Institute of Electrical and Electronics Engineers (IEEE) The IEEE 802.11 standard governs the WLAN environment. There are amendments to the IEEE 802.11 standard that describe the characteristics for different standards of wireless comms. Wireless standards use the 2.4/5 GHz frequency bands. Collectively these technologies are referred to as Wi-Fi. Another org, the Wi-Fi Alliance, is responsible for testing wireless LAN devices from different manufacturers. The Wi-Fi logo on a device means that this equipment meets the standards and should operate with other devices that use the same standard.

Wireless routers using the 802.11 standards have multiple settings that have to be configured, including:
Network Mode-> Determines the type of technology that must be supported (802.11b, 802.11g, 802.11n, mixed mode)
Network Name (SSID)-> Used toidentify the WLAN. All devices that wish to participate in the WLAN must have the same SSID.
Standard Channel-> Specifies the channel over which communication will occur. By default, this is set to 'Auto' to allow the access point (AP) to determine the optimum channel to use.
SSID Broadcast-> Determines if the SSID will be broadcast to all devices within range. By default, set to 'Enabled'.
SSID==Service Set Identifier.

Excerpt from Cisco NetAcad:
"The 802.11 protocol can provide increased throughput based on the wireless network environment. If all wireless devices connect with the same 802.11 standard, maximum speeds can be obtained for that standard. If the access point is configured to accept only one 802.11 standard, devices that do not use that standard cannot connect to the access point.

A mixed mode wireless network environment can include devices that use any of the existing Wi-Fi standards. This environment provides easy access for older devices that need a wireless connection but do not support the latest standards.

When building a wireless network, it is important that the wireless components connect to the appropriate WLAN. This is done using the SSID.

The SSID is a case-sensitive, alphanumeric string that contains up to 32 characters. It is sent in the header of all frames transmitted over the WLAN. The SSID is used to tell wireless devices, called wireless stations (STAs), which WLAN they belong to and with which other devices they can communicate.

We use the SSID to identify a specific wireless network. It is essentially the name of the network. Wireless routers usually broadcast their configured SSIDs by default. The SSID broadcast allows other devices and wireless clients to automatically discover the name of the wireless network. When the SSID broadcast is disabled, you must manually enter the SSID on wireless devices.

Disabling SSID broadcasting can make it more difficult for legitimate clients to find the wireless network. However, simply turning off the SSID broadcast is not sufficient to prevent unauthorized clients from connecting to the wireless network. All wireless networks should use the strongest available [[Sec+Notes|encryption]] to restrict unauthorized access."

## Communication Protocols

Networking Protocols define many aspects of communication including:

- Message Format-> When a message is sent it must use a specific format or structure. Format depends on the type of message and the channel used to deliver the message.
- Message Size-> The rules that govern the size of the pieces communicated across the network are very strict. They also vary by the channel being used. When a long message is sent from one host to another on a network, it may be required to break it down into smaller pieces. To ensure the message can be delivered reliably.
- Timing-> Many network communication functions are dependent on timing. Timing determines the speed at which bits are transmitted across the network. It also affects when an individual host can send data and the total amount of data that can be sent in any one transmission.
- Encoding-> Messages sent across the network are first converted into bits by the sending host. Each bit is encoded into a pattern of sounds, light waves, or electrical impulses depending on the network media over which the bits are transmitted. The destination host receives and decodes the signals in order to interpret the message.
- Encapsulation-> Each message on a network must include a header that contains addressing information that identifies the source and destination hosts, otherwise it cannot be delivered. Encapsulation is the process of adding this information to the pieces of data that make up the message. In addition to addressing, there may be other information in the header that ensures that the message is delivered to the correct application on the destination host.
- Message Pattern-> Some messages require an acknowledgement before the next message can be sent. This type of request/response pattern is a common aspect of many networking protocols. However, there are other types of messages that may be simply streamed across the network, without concern as to whether they reach their destination.

## Communication Standards

### The Internet and Standards

A standard is a set of rules that determines how something must be done. Networking and internet standards ensure that all devices connecting to a network implement the same set of rules or protocols in the same manner. Using standards, it is possible for different types of devices to send information to each other over the internet. A laptop can send email to a mobile phone as long as the same standards are used on both devices.

### Network Standards Organizations

Different organizations maintain, develop, and publish different standards after a cycle of discussion, problem solving, and testing. Some of these organizations are the Internet Engineering Task Force (IETF), the Internet Assigned Numbers Authority (IANA), the Internet Corporation for Assigned Names and Numbers (ICANN), etc.

The IETF publishes internet standards in documents known as Request for Comments (RFC).

## Network Communication Models

### TCP/IP Model

A layered model depicts the operation of the protocols occurring within each layer, as well as the interaction with the layers above and below it. The layered model has many benefits:

- Assists in protocol design, because protocols that operate at a specific layer have defined information that they act upon and a defined interface to the layers above and below.
- Fosters competition because products from different vendors can work together.
- Enables technology changes to occur at one level without affecting other levels.
- Provides a common language to describe networking functions and capabilities.

The first layered model for internetwork communications was created in the early 1970s and is referred to as the internet model. It defines four categories of functions that must occur in order for communications to be successful. The suite of TCP/IP protocols that are used for internet communications follows the structure of this model. Because of this, the internet model is commonly referred to as the TCP/IP model.

TCP/IP Model Layer -> Description

- Application -> Represents data to the user, plus encoding and dialog control.
- Transport -> Supports communication between various devices across diverse networks.
- Internet -> Determines the best path through the network.
- Network Access -> Controls the hardware devices and media that make up the network.

### The OSI Reference Model

There are two basic types of models that we use to describe the functions that must occur in order for network communications to be successful: protocol models and reference models.

- Protocol Model: This model closely matches the structure of a particular protocol suite. A protocol suite includes the set of related protocols that typically provide all the functionality required for people to communicate with the data network. The TCP/IP model is a protocol model because it describes the functions that occur at each layer of protocols within the TCP/IP suite.
- Reference Model: This type of model describes the functions that must be completed at a particular layer, but does nt specify exactly how a function should be accomplished. A reference model is not intended to provide a sufficient level of detail to define precisely how each protocol should work at each layer. The primary purpose of a reference model is to aid in clearer understanding of the functions and processes necessary for network communications.

The most widely known internetwork reference model was created by the Open Systems Interconnection (OSI) project at the International Organization for Standardization (ISO). It is used for data network design, operation specifications, and troubleshooting. This model is commonly referred to as the OSI model.

OSI Model Layer -> Description

- 7-Application -> The application layer contains protocols used for process-to-process communications.
- 6-Presentation -> The presentation layer provides for common representation of the data transferred between application layer services.
- 5-Session -> The session layer provides services to the presentation layer to organize its dialogue and to manage data exchange.
- 4-Transport -> The transport layer defines services to segment, transfer, and reassemble the data for individual communications between the end devices.
- 3-Network -> The network layer provides services to exchange the individual pieces of data over the network between identified end devices.
- 2-Data Link -> The data link layer protocols describe methods for exchanging data frames between devices over a common media.
- 1-Physical -> The physical layer protocol describes the mechanical, electrical, functional, and procedural means to activate, maintain, and de-activate physical connections for a bit transmission to and from a network end device.

### OSI Model and TCP/IP Model Comparison

The TCP/IP model is a method of visualizing the interactions of the various protocols that make up the TCP/IP protocol suite. It does not describe the general functions that are necessary for all networking communications. It describes the networking functions specific to those protocols in use in the TCP/IP protocol suite. For example, at the network access layer, the TCP/IP protocol suite does not specify which protocols to use when transmitting over a physical medium, nor the method of encoding the signals for transmission. OSI layers 1 and 2 discuss the necessary procedures to access the media and the physical means to send data over a network.

The protocols that make up the TCP/IP protocol suite can be described in terms of the OSI reference model. The functions that occur at the internet layer in the TCP/IP model are contained in the network layer of the OSI model. The transport layer functionality is the same between both models. However, the network access layer and the application layer of the TCP/IP model are further divided in the OSI model to describe discrete functions that must occur at these layers.

OSI Model --- TCP/IP Model

7-Application
6-Presentation  == Application
5-Session

4-Transport == Transport

3-Network == Internet

2-Data Link == Network Access
1-Physical

*OSI layer 3, the network layer, maps directly to the TCP/IP internet layer. This layer is used to describe protocols that address and route messages through an internetwork.
*OSI layer 4, the transport layer, maps directly to the TCP/IP transport layer. This layer describes general services and functions that provide ordered and reliable delivery of data between source and destination hosts.
*The TCP/IP application layer includes several protocols that provide specific functionality to a variety of end user       applications. The OSI model layers 5, 6, and 7 are used as references for application software developers and vendors to    produce applications that operate on networks.
*Both the TCP/IP and OSI models are commonly used when referring to protocols at various layers. Because the OSI model separates the data link layer from the physical layer, it is commonly used when referring to these lower layers.

TCP protocol is responsible for guaranteeing reliable delivery.
IP protocol is used by routers to forward messages.

## Network Media

### Three Media Types

Data is transmitted across a network on media. The media provides the channel over which the message travels from source to destination. Modern networks primarily use three types of media to interconnect devices:

- Metal wires within cables: Data is encoded into electrical impulses.
- Glass or plastic fibers within cables (fiber-optic cable): Data is encoded into pulses of light.
- Wireless transmission: Data is encoded via modulation of specific frequencies or electromagnetic waves.

### Common Network Cables

- Twisted-Pair Cable: Ethernet technology generally uses twisted-pair cables to interconnect devices. Because Ethernet is the foundation for most local networks, twisted-pair is the most commonly encountered type of network cabling. In twisted-pair, wires are grouped in pairs and twisted together to reduce interference. The pairs of wires are colored so that you can identify the same wire at each end. Typically, in each pair, one of the wires is a solid color and its partner is the same color striped onto a white background.
- Coaxial Cable: Coaxial was one of the earliest types of network cabling developed. Coaxial cable is the kind of copper cable used by cable TV companies. It is also used for connecting the various components which make up satellite communication systems. Coaxial cable has a single rigid copper core that conducts the signal. This core is typically surrounded by a layer of insulation, braided metal shielding, and a protective jacket. It is used as a high-frequency transmission line to carry high-frequency or broadband signals.
- Fiber-Optic Cable: Fiber-optic cable can be either glass or plastic with a diameter about the same as a human hair and it can carry digital information at very high speeds over long distances. Because light is used instead of electricity, electrical interference does not affect the signal. Fiber-optic cables have many uses as well as communications. They are also used in medical imaging, medical treatment, and mechanical engineering inspection. They have a very high bandwidth, which enables them to carry very large amounts of data. Fiber is used in backbone networks, large enterprise environments, and large data centers. It is also used extensively by telephone companies.

## Encapsulation and the Ethernet Frame

Ethernet is technology commonly used in local area networks. Devices access the Ethernet LAN using an Ethernet Network Interface Card (NIC). Each Ethernet NIC has a unique address permanently embedded on the card known as a Media Access Control (MAC) address. The MAC address for both the source and destination are fields in an Ethernet frame.

### Encapsulation

A message that is sent over a computer network follows specific format rules in order for it to be delivered and processed.

The process of placing one message format inside another message format is called encapsulation. De-encapsulation occurs when the process is reversed by the recipient.

Each computer message is encapsulated in a specific format, called a frame, before it is sent over a network. A frame acts like an envelope; it provides the address of the intended destination and the address of the source host. The format and contents of a frame are determined by the type of message being sent and the channel over which it is communicated. Messages that are not correctly formatted are not successfully delivered to or processed by the destination host.

Similar to sending a letter, a message that is sent over a computer network follows specific format rules for it to be delivered and processed.

Internet Protocol (IP) is a protocol with a similar function to the envelope example. The fields of the Internet Protocol version 6 (IPv6) packet identify the source of the packet and its destination. IP is responsible for sending a message from the message source to destination over one or more networks.

The Preamble and Start Frame Delimiter (SFD) indicate the beginning of an Ethernet frame.

Ethernet operates at layer 2, the data link layer, of the OSI model.

## The Access Layer

- Ethernet switches make their forwarding decision based on destination MAC address.
- Ethernet switches add entries to their MAC address table based on the source MAC address.
- When a switch receives an Ethernet frame and the destination MAC address of that frame is not in its MAC
- Ethernet hubs are considered obsolete.
- A layer 2 switch determines how to handle incoming frames by using its MAC address table. When an incoming frame contains a destination MAC address that is not in the table, the switch forwards the frame out all ports, except for the port on which it was received.
- If a MAC address is found in the MAC address table, then data is sent to the associated switch port. If the MAC address is not found in the MAC address table, the data is sent to all switch ports that have devices attached to the same network.
- A switch builds a MAC address table by inspecting incoming layer 2 frames and recording the source MAC address found in the frame header. The discovered and recorded MAC address is then associated with the port used to receive the frame.
- The Frame Check Sequence (FCS) field in a frame is used to detect any errors in the transmission and receipt of a frame. This is done by comparing the Cyclic Redundancy Check (CRC) value within the frame against the computed CRC value of the frame. If the two values do not match, then the frame is discarded.
- A switch builds a MAC address table of MAC addresses and associated port numbers by examining the source MAC address found in inbound frames. To forward a frame onward, the switch examines the destination MAC address, looks in the MAC address for a port number associated with that destination MAC address, and sends it to the specific port. If the destination MAC address is not in the table, the switch forwards the frame out all ports except the inbound port that originated the frame.
- To maintain the MAC address table, the switch uses the source MAC address of the incoming ackets and the port that the packets enter. The destination address is used to select the outgoing port.
- Switched build their MAC address tables based on the source MAC address of incoming frames. Broadcast frames and frames with a destination MAC address that is not in the MAC address table are flooded out all active ports except the one that received the frame. Unicast frames are not always forwarded. Received frames with a destination MAC address that is associated with the switch port on which it is received are not forwarded because the destination exists on the network segment connected to that port.

Related: [[AWS_NetworkingBasics]]
