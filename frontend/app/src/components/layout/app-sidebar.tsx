import { useState } from "react";
import { Link, useLocation } from "react-router-dom";
import {
  Search,
  Database,
  Settings,
  LayoutDashboard,
  Plus,
  BarChart3,
  Bell,
  ChevronUp,
  LogOut,
  Shield,
  CircleDot,
  BookOpen,
} from "lucide-react";

import {
  Sidebar,
  SidebarContent,
  SidebarFooter,
  SidebarGroup,
  SidebarGroupContent,
  SidebarGroupLabel,
  SidebarHeader,
  SidebarMenu,
  SidebarMenuButton,
  SidebarMenuItem,
  useSidebar,
} from "@/components/ui/sidebar";
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu";
import { Avatar, AvatarFallback } from "@/components/ui/avatar";
import { Badge } from "@/components/ui/Badge";
import { StartInvestigationDialog } from "@/features/issues/brief/StartInvestigation";
import { useJwtAuth } from "@/lib/auth/jwt-context";
import { useRole } from "@/lib/auth";
import { useNotifications } from "@/lib/notifications";
// IMPORTANT: OrgSelector is critical for multi-tenant support - DO NOT REMOVE
import { OrgSelector } from "@/lib/auth/org-selector";

const mainNavItems = [
  {
    title: "Dashboard",
    url: "/",
    icon: LayoutDashboard,
  },
  {
    title: "Investigations",
    url: "/investigations",
    icon: Search,
  },
  {
    title: "Issues",
    url: "/issues",
    icon: CircleDot,
  },
  {
    title: "Data Sources",
    url: "/datasources",
    icon: Database,
  },
  {
    title: "Usage",
    url: "/usage",
    icon: BarChart3,
  },
  {
    title: "Knowledge",
    url: "/knowledge",
    icon: BookOpen,
  },
  {
    title: "Notifications",
    url: "/notifications",
    icon: Bell,
  },
];

export function AppSidebar() {
  const location = useLocation();
  const { state } = useSidebar();
  const { logout, org } = useJwtAuth();
  const { isAdmin, isMember } = useRole();
  const { unreadCount } = useNotifications();
  const [startOpen, setStartOpen] = useState(false);

  // Build settings nav items based on role
  // Admin link only visible to admin/owner roles
  const settingsNavItems = [
    {
      title: "Settings",
      url: "/settings",
      icon: Settings,
    },
    // Only show Admin to admin/owner roles
    ...(isAdmin
      ? [
          {
            title: "Admin",
            url: "/admin",
            icon: Shield,
          },
        ]
      : []),
  ];

  return (
    <Sidebar collapsible="icon">
      <SidebarHeader>
        <SidebarMenu>
          <SidebarMenuItem>
            <SidebarMenuButton size="lg" asChild>
              <Link to="/">
                <div className="flex aspect-square size-8 items-center justify-center rounded-lg bg-primary text-primary-foreground">
                  <Search className="size-4" />
                </div>
                <div className="grid flex-1 text-left text-sm leading-tight">
                  <span className="truncate font-semibold">Dataing</span>
                  <span className="truncate text-xs text-muted-foreground">
                    {org?.name ?? "Data Quality"}
                  </span>
                </div>
              </Link>
            </SidebarMenuButton>
          </SidebarMenuItem>
          {/*
           * IMPORTANT: OrgSelector dropdown for multi-tenant organization switching
           * This component is CRITICAL for users with multiple organization memberships
           * DO NOT REMOVE - it allows users to switch between organizations
           * The component auto-hides when user has only one org membership
           */}
          <SidebarMenuItem>
            <OrgSelector />
          </SidebarMenuItem>
        </SidebarMenu>
      </SidebarHeader>

      <SidebarContent>
        {/* Quick action: the brief editor in new mode, over this page */}
        {isMember && (
          <SidebarGroup>
            <SidebarMenu>
              <SidebarMenuItem>
                <SidebarMenuButton
                  tooltip="Investigate…"
                  onClick={() => setStartOpen(true)}
                >
                  <Plus className="size-4" />
                  <span>Investigate…</span>
                </SidebarMenuButton>
              </SidebarMenuItem>
            </SidebarMenu>
            <StartInvestigationDialog
              open={startOpen}
              onOpenChange={setStartOpen}
            />
          </SidebarGroup>
        )}

        {/* Main Navigation */}
        <SidebarGroup>
          <SidebarGroupLabel>Platform</SidebarGroupLabel>
          <SidebarGroupContent>
            <SidebarMenu>
              {mainNavItems.map((item) => (
                <SidebarMenuItem key={item.url}>
                  <SidebarMenuButton
                    asChild
                    isActive={
                      location.pathname === item.url ||
                      (item.url !== "/" &&
                        location.pathname.startsWith(item.url))
                    }
                    tooltip={item.title}
                  >
                    <Link to={item.url}>
                      <item.icon className="size-4" />
                      <span>{item.title}</span>
                      {item.title === "Notifications" && unreadCount > 0 && (
                        <Badge
                          variant="destructive"
                          className="ml-auto h-5 min-w-[1.25rem] px-1 text-xs"
                        >
                          {unreadCount > 99 ? "99+" : unreadCount}
                        </Badge>
                      )}
                    </Link>
                  </SidebarMenuButton>
                </SidebarMenuItem>
              ))}
            </SidebarMenu>
          </SidebarGroupContent>
        </SidebarGroup>

        {/* Settings */}
        <SidebarGroup>
          <SidebarGroupLabel>Settings</SidebarGroupLabel>
          <SidebarGroupContent>
            <SidebarMenu>
              {settingsNavItems.map((item) => (
                <SidebarMenuItem key={item.url}>
                  <SidebarMenuButton
                    asChild
                    isActive={
                      location.pathname === item.url ||
                      (item.url !== "/settings" &&
                        location.pathname.startsWith(item.url))
                    }
                    tooltip={item.title}
                  >
                    <Link to={item.url}>
                      <item.icon className="size-4" />
                      <span>{item.title}</span>
                    </Link>
                  </SidebarMenuButton>
                </SidebarMenuItem>
              ))}
            </SidebarMenu>
          </SidebarGroupContent>
        </SidebarGroup>
      </SidebarContent>

      <SidebarFooter>
        <SidebarMenu>
          <SidebarMenuItem>
            <DropdownMenu>
              <DropdownMenuTrigger asChild>
                <SidebarMenuButton
                  size="lg"
                  className="data-[state=open]:bg-sidebar-accent data-[state=open]:text-sidebar-accent-foreground"
                >
                  <Avatar className="h-8 w-8 rounded-lg">
                    <AvatarFallback className="rounded-lg">
                      {org?.name?.charAt(0) ?? "U"}
                    </AvatarFallback>
                  </Avatar>
                  <div className="grid flex-1 text-left text-sm leading-tight">
                    <span className="truncate font-semibold">
                      {org?.name ?? "User"}
                    </span>
                    <span className="truncate text-xs">
                      {org?.slug ?? "Organization"}
                    </span>
                  </div>
                  <ChevronUp className="ml-auto size-4" />
                </SidebarMenuButton>
              </DropdownMenuTrigger>
              <DropdownMenuContent
                className="w-[--radix-dropdown-menu-trigger-width] min-w-56 rounded-lg"
                side={state === "collapsed" ? "right" : "top"}
                align="end"
                sideOffset={4}
              >
                <DropdownMenuItem asChild>
                  <Link to="/settings">
                    <Settings className="mr-2 size-4" />
                    Settings
                  </Link>
                </DropdownMenuItem>
                <DropdownMenuSeparator />
                <DropdownMenuItem onClick={logout}>
                  <LogOut className="mr-2 size-4" />
                  Log out
                </DropdownMenuItem>
              </DropdownMenuContent>
            </DropdownMenu>
          </SidebarMenuItem>
        </SidebarMenu>
      </SidebarFooter>
    </Sidebar>
  );
}
