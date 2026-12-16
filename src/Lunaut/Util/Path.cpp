#include "project.hpp"
#include "build.hpp"
#include "fflag_core.hpp"
#include "fflag.hpp"

#include "core.d.hpp"

#include <cstdlib>

namespace lunaut
{
namespace
{
namespace priv
{

constexpr std::string_view home_variable = "${HOME}";
constexpr std::string_view short_home_variable = "$HOME";

std::optional<std::string> get_home_directory();
bool is_home_path(std::string_view value);
bool is_path_boundary(const std::string& value, size_t position);
void expand_home_variable(std::string& value, std::string_view variable, const std::string& home, bool require_boundary);

}
}

std::filesystem::path stdx::expand_path(std::string_view value)
{
	std::string expanded(value);
	std::optional<std::string> home = priv::get_home_directory();

	if (!home)
	{
		return std::filesystem::path(expanded);
	}

	if (priv::is_home_path(expanded))
	{
		expanded.replace(0, 1, *home);
	}

	priv::expand_home_variable(expanded, priv::home_variable, *home, false);
	priv::expand_home_variable(expanded, priv::short_home_variable, *home, true);
	return std::filesystem::path(expanded);
}

std::filesystem::path stdx::canonicalize_path(const std::filesystem::path& path)
{
	std::error_code error;
	std::filesystem::path canonical = std::filesystem::weakly_canonical(path, error);

	if (error)
	{
		return path.lexically_normal();
	}

	return canonical;
}

namespace
{
namespace priv
{

std::optional<std::string> get_home_directory()
{
#if LUNAUT_PLATFORM_WINDOWS
	const char* profile = std::getenv("USERPROFILE");

	if (profile != nullptr && *profile != '\0')
	{
		return std::string(profile);
	}

	const char* drive = std::getenv("HOMEDRIVE");
	const char* path = std::getenv("HOMEPATH");

	if (drive != nullptr && *drive != '\0' && path != nullptr && *path != '\0')
	{
		return std::string(drive) + path;
	}
#else
	const char* home = std::getenv("HOME");

	if (home != nullptr && *home != '\0')
	{
		return std::string(home);
	}
#endif

	return std::nullopt;
}

bool is_home_path(std::string_view value)
{
	return !value.empty() && value[0] == '~' && (value.size() == 1 || value[1] == '/' || value[1] == '\\');
}

bool is_path_boundary(const std::string& value, size_t position)
{
	return position >= value.size() || value[position] == '/' || value[position] == '\\';
}

void expand_home_variable(std::string& value, std::string_view variable, const std::string& home, bool require_boundary)
{
	size_t position = value.find(variable);

	while (position != std::string::npos)
	{
		size_t after = position + variable.size();

		if (!require_boundary || is_path_boundary(value, after))
		{
			value.replace(position, variable.size(), home);
			position = value.find(variable, position + home.size());
			continue;
		}

		position = value.find(variable, after);
	}
}

}
}

}
