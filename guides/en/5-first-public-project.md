# 5. Publish your first project

Once something is public, the whole world can see and copy it. **Even if you make it private again right away, you can't take back copies that others already made.** So take your time.

## What to publish

It doesn't have to be code. A tidy list, a template, a guide or a set of AI prompts all work. Pick something small that others can use right away.

Don't publish company files, customer data, other people's private information, images or music you have no rights to, or other people's work copied as is.

## Have your AI prepare it

```text
I want to publish my project "...". Prepare it in a brand-new folder and don't make my-github public. Write the README using templates/project-readme.md, run the pre-publish check, and tell me in plain words what it found and which files will be public. Don't publish until I say yes.
```

## Six things for you to check

- [ ] Someone outside the field can tell from the first two sentences what this is and who it's for.
- [ ] There are no passwords, keys, email addresses, phone numbers or file paths containing your username.
- [ ] There is nothing private about you or anyone else. You have checked the screenshots too.
- [ ] You made every file yourself, or its license allows you to include it.
- [ ] You followed the README from the top and it worked.
- [ ] You have chosen a license.

A **license** says what others may do with your work. Without one, all rights are reserved and others can't freely use it. If you're happy for people to use and change it, MIT is a common choice. If you're unsure, ask your AI to compare the options, or see https://choosealicense.com .

## Go public

Put it in its own private repository first, look at the page yourself, and then make it public:

1. Open https://github.com/new , name the project, choose **Private**, turn on **Add README**, and click **Create repository**.
2. If your AI can only enter the repositories you chose, add this one to the list. See [the last section of Guide 2](2-connect-your-ai.md#if-your-ai-cant-see-the-repository).
3. Tell your AI: "Put the prepared files into this new repository. Keep it private." Then open the page and read it through.
4. When you're happy, go to the repository page → **Settings** → **Danger Zone** at the bottom → **Change visibility** → follow the prompts.

For the last step you can also tell your AI: "I've checked it and I agree to make this repository public."

Afterwards, click the gear next to **About** on the right of the repository page. Add a one-line description and a few topics so people can find it.

## If you publish a key by accident

1. **Go to the site that issued the key, cancel it and get a new one, first of all.** Deleting it from GitHub isn't enough, because old versions still contain it.
2. Then have your AI clean up using the [official instructions](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).

By default, GitHub blocks some keys from being pushed to public repositories, but not all of them. Don't rely on it alone.

Next: [daily digest and trying projects](6-daily-digest.md).

Official docs: [Repository visibility](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility) · [Licenses](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)
