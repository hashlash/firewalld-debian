


# log, audit support
# source.
# explicit ipv4 or ipv6 rules
# special rules for libvirt

"""
Rich language documentation
===========================

zone <name>
  <name> is a zone name

interface <interface>
  <interface> is an interface name 











proto <protocol>
  ipv4: -m <protocol>
  ipv6: -m ipv6header --header <protocol>




















target <action>
  ! only valid in a zone, sets the final action
  action is either accept, %%reject%%, drop or reject <type>

masquerade
  








"""
